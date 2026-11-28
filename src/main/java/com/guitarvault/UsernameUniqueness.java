package com.guitarvault;

import jakarta.persistence.EntityManagerFactory;
import org.springframework.beans.factory.InitializingBean;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.jdbc.core.JdbcTemplate;

@Configuration
public class UsernameUniqueness {
    @Bean
    InitializingBean usernameIndex(EntityManagerFactory schema, JdbcTemplate jdbc) {
        // Run after Hibernate creates/upgrades users; generated keys also cover existing accounts.
        return () -> {
            try (var connection = jdbc.getDataSource().getConnection()) {
                String database = connection.getMetaData().getDatabaseProductName();
                if (database.equals("H2")) {
                    jdbc.execute("alter table users add column if not exists username_key varchar(255) generated always as (lower(username))");
                    jdbc.execute("create unique index if not exists idx_users_username_ci on users(username_key)");
                } else if (database.equals("PostgreSQL")) {
                    jdbc.execute("create unique index if not exists idx_users_username_ci on users(lower(username))");
                } else {
                    throw new IllegalStateException("Username uniqueness requires H2 or PostgreSQL");
                }
            }
        };
    }
}
