package com.guitarvault;

import java.util.*;
import java.util.concurrent.*;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.support.TransactionTemplate;
import org.springframework.web.server.ResponseStatusException;
import static org.assertj.core.api.Assertions.*;

@SpringBootTest(properties = {"spring.datasource.url=jdbc:h2:mem:profile-races;DB_CLOSE_DELAY=-1", "app.appointment-reminders.enabled=false"})
class ProfileConcurrencyTests {
    @Autowired UserRepository users;
    @Autowired ProfileService profiles;
    @Autowired org.springframework.transaction.PlatformTransactionManager transactions;

    @Test void aCachedAccountCannotUndoAPasswordResetOrSuspension() {
        var tx = new TransactionTemplate(transactions);
        for (boolean suspend : List.of(false, true)) {
            var account = new User();
            account.setUsername("profile-race-" + UUID.randomUUID());
            account.setEmail(account.getUsername() + "@example.test");
            account.setPasswordHash("old-password");
            Long id = users.saveAndFlush(account).getId();
            try {
                tx.executeWithoutResult(status -> {
                    users.findById(id).orElseThrow(); // Same cached entity as a request opened before the security change.
                    try (var worker = Executors.newSingleThreadExecutor()) {
                        worker.submit(() -> tx.executeWithoutResult(other -> {
                            var secured = users.findForUpdate(id).orElseThrow();
                            secured.setPasswordHash("new-password");
                            secured.setPasswordResetHash(null);
                            secured.setSuspended(suspend);
                        })).get(10, TimeUnit.SECONDS);
                    } catch (Exception e) { throw new AssertionError(e); }
                    Map<String,String> form = new HashMap<>();
                    for (String field : List.of("displayName", "instrument", "level", "city", "country", "bio", "spotifyUrl", "deezerUrl", "websiteUrl")) form.put(field, "");
                    form.put("bio", "Profile update");
                    if (suspend) assertThatThrownBy(() -> profiles.save(id, form, List.of(), null, false))
                            .isInstanceOf(ResponseStatusException.class);
                    else profiles.save(id, form, List.of(), null, false);
                    // A refused profile save marks the surrounding transaction for rollback.
                    if (suspend) status.setRollbackOnly();
                });
                var stored = users.findById(id).orElseThrow();
                assertThat(stored.getPasswordHash()).isEqualTo("new-password");
                assertThat(stored.isSuspended()).isEqualTo(suspend);
                assertThat(stored.getBio()).isEqualTo(suspend ? null : "Profile update");
            } finally { users.deleteById(id); }
        }
    }
}
