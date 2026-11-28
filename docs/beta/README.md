# Small beta: collector, vintage shop and luthier

Use this kit to observe three people trying Guitar Vault with its Help guides. The automated checks verify behaviour; these sessions check whether people can find and understand the actions. Participant task observations have **not yet been reported**.

## Start with the three core journeys

Use the new [English tasks](en/core-journeys.md) or [French tasks](fr/core-journeys.md) to test collection setup, shop listings and visits, and repair quotes. Assign `user@guitar-vault.test` to the collector, `superuser@guitar-vault.test` to the vintage shop operator and `editor@guitar-vault.test` to the luthier. The collector and shop operator must use different accounts so they can negotiate a visit. The operator lists a separate sample guitar; the collector’s guitar is used for the repair.

Run these handoffs in order: operator publishes shop and listing + luthier publishes workshop → collector requests a viewing and repair → operator proposes a time, luthier sends quote → collector confirms and approves → luthier proposes extra work → collector declines → luthier revises → collector approves → luthier marks ready → collector confirms pickup → luthier records collection. Keep replies and proposed prices fictitious. Allow 30–45 minutes, plus discussion; this is a planning estimate, not observed timing.

Before each decision, ask what the participant expects next and who can see the information. Record attempts in the session notes without coaching. Check both desktop and phone-sized screens. Verify that public listings show only the explicit sale description and photo, that pending visits are not reserved, and that declined extra work keeps repairs paused. Capture hesitation about the price, currency, scope, time zone or approval status.

The longer ownership-transfer tasks below remain available as a separate follow-up session; in that scenario the shop account takes the buyer role. Human observations remain **not yet reported**.

## Prepare a local session

From the application directory, with Java 21 available:

```sh
./mvnw spring-boot:run -Dspring-boot.run.profiles=fixtures
```

Open <http://localhost:8082>. This local-only demo uses its own persistent database and session cookie, separate from the ordinary app. Keep it on the local machine; this kit does not set up remote access. Three people can take turns on that machine, each with a separate browser profile. For a remote beta, the operator must first provide an appropriately configured test deployment and test accounts.

| Role | Login email | Exact username |
| --- | --- | --- |
| Collector / owner | `user@guitar-vault.test` | `demo_user` |
| Shop operator / buyer in transfer follow-up | `superuser@guitar-vault.test` | `demo_superuser` |
| Luthier | `editor@guitar-vault.test` | `demo_editor` |

The initial demo password is `DemoGuitar2026!`. These are fictitious accounts; use them only on the local demo. If this demo was already loaded, it retains previously changed passwords and data. Do not reset or delete its database to run a session. Use an agreed session label such as `BETA-2026-11-16-A` for new instrument and document titles. The same account in two windows without separate browser profiles will share a session.

Use the [sample files](fixtures/README.md), not real invoices or personal documents. Pick English or French in the app. For the core session, give each participant their role in the [English core tasks](en/core-journeys.md) or [French core tasks](fr/core-journeys.md), plus the session label. For a separate transfer session, use the appointment warm-up and corresponding role sections of the [English transfer tasks](en/tasks.md) or [French transfer tasks](fr/tasks.md). Test one phone-sized viewport as well as a desktop. A returning luthier may already have a workshop; update that workshop rather than creating another account.

## Facilitate without coaching

1. Explain that the app is being tested, not the participant. Ask them to say what they expect an action to do.
2. Let participants use `/help` whenever they want. Note when they open a guide and whether it answers their question.
3. Use [session notes](session-notes-template.md) to record completion, time, wrong turns and prompts. If they need a hint, record the exact hint; do not mark that task as independent success.
4. For the core session, follow the handoffs above. For the transfer follow-up, run the phases in order: luthier prepares workshop → appointment negotiation and confirmation → owner prepares → luthier reports → owner proposes → buyer accepts → owner and buyer review privacy. Pause at each handoff until the next role is ready.
5. Before each sharing or transfer action, ask the participant to predict who will see the notes, photos, invoice, report and selected certificate. Record their prediction before checking the result.
6. Ask each person which label or page was least clear, what they expected next, and what they would change first. Use participant IDs in notes, rather than names or email addresses.

A useful planning allowance is 30–45 minutes for the coordinated journey, with extra time for discussion. This is a session budget, not a measured completion time.

## Facilitator verification checklist

These are the expected outcomes, separate from the participant goals:

- [ ] Before adding an instrument, musician and luthier request, counter-propose and confirm an appointment with an explicit time zone. Only those participants see its conversation, even after the later transfer.
- [ ] The owner creates one uniquely named instrument with private notes, a photo, an invoice and a certificate.
- [ ] The luthier publishes or finds their workshop. Its professional identity remains **unverified** unless an administrator has separately reviewed it; profile creation must not imply verification.
- [ ] The owner requests an authenticity assessment from that workshop. The luthier sees the assigned request without access to the rest of the owner’s collection.
- [ ] The luthier records a report and a reasoned correction. Both revisions remain available. Their private invoice and explicitly shared evidence have different visibility.
- [ ] The owner selects only the certificate for the buyer. Before acceptance, the buyer sees identifiers and a file count, without selected-file download access or private request text.
- [ ] Acceptance moves the same instrument into the buyer’s collection. The report revisions and shared evidence are readable; the owner’s private invoice, notes and photo stay private.
- [ ] The former owner can find their private archive and original files, without access to the buyer’s private collection.
- [ ] The buyer can rename and archive their certificate personally, restore it and download it. The owner’s labels and original transfer labels remain unchanged.
- [ ] An unused upload can be deleted after confirmation. Report or transfer evidence cannot be deleted; archiving stays available.
- [ ] Participants can find the relevant Help guide in their chosen language on desktop and mobile.

## Decide what to fix

Record an issue as **blocking** if a core task cannot finish, data is lost, or private information reaches another role. Record it as **confusing** if it needs a prompt or causes an incorrect sharing prediction. Record cosmetic suggestions separately. Include reproducible steps, expected/actual behaviour, role, language and viewport, using synthetic data only.

Before inviting more testers, resolve blocking issues and repeat the affected scenario. Agree on fixes for repeated navigation or privacy misunderstandings. Three participants provide observations, not proof of general usability or a production release approval.

## Automated evidence

- [Latest automated test record](automated-results.md)
- [Browser test setup and reports](../../tests/e2e/README.md)
- [User guides](../user-guide/README.md)

Keep completed human-session notes outside the public Help catalog and out of Git unless they contain only anonymised observations approved for sharing. This folder is not included in the website’s Help catalog.

## Current session preparation

Session `BETA-2026-11-16-A` was prepared on 2026-11-16. The facilitator reported three participants ready, using separate browser profiles on one computer. The local demo and the three account logins were checked, and the shop operator’s first listing task was issued. These are setup checks, not observed participant successes. No task completion, duration or hesitation has been reported as of 2026-11-17.

Local notes are under `target/beta-sessions/BETA-2026-11-16-A/session-notes.md`, excluded from Git and from public Help. Copy them to an agreed private location before cleaning `target/`. Verify that the demo is running before resuming; a setup check does not establish that it is still running on a later day. Preserve the session label when continuing so the participants can recognise their records.
