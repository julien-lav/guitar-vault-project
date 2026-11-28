# Automated beta checks

Participant-session setup was checked on 2026-11-16; no participant task outcomes have been reported as of 2026-11-17. The login preflight is not part of the automated journey counts or human usability results below.

## 2026-11-17: dashboard priorities

The dashboard now presents attention items and upcoming confirmed visits before collection counts and cards. Action labels precede item titles and use larger text. Available studio replies appear in the attention list and prevent a misleading caught-up message. Updated both getting-started guides and the browser setup documentation.

Verification: all 27 focused Maven tests passed (`DashboardTests`: 15, `DashboardOverviewTests`: 2, `PersonalDashboardTests`: 5, `HelpTests`: 5), including studio-reply visibility and the caught-up state. All 6 dashboard-focused Chromium steps passed, covering caught-up and pending-quote states in English and French at 320/390/768/1024/1365px, confirmed visits, keyboard navigation, task removal after approval, unrelated-account privacy and navigation without JavaScript. Phone and desktop screenshots were reviewed; no browser errors were recorded. CSS build and whitespace checks passed.

Artifacts: `target/e2e/20261117T110323Z-156b44fa/` includes the report, screenshots, traces, server log and `maven-dashboard-tests.log`. Repeat with `tests/e2e/test_dashboard_layout.py`. An earlier run stopped at a three-second startup HTTP probe timeout; the harness now retries transient probe failures within its overall startup deadline. The complete browser journey and full Maven suite were not rerun for this scoped change. Human participant results remain unreported.

## 2026-11-17: repair approval hierarchy

Repair pages now lead with workshop status, current price, full scope and the available decision. The original request is expanded before intake and collapsed afterward; workshop activity is expandable with native keyboard-accessible controls. Additional-work proposals keep the current approved agreement visible above replacement terms. Both public luthier guides describe the layout.

Verification: all 26 focused Maven tests passed (`WorkshopJobTests`: 13, `LuthierTests`: 8, `HelpTests`: 5), plus all 7 steps of the repair-focused Chromium journey. The browser checks cover 320/390/768/1365px quote hierarchy, keyboard expansion, request visibility before intake, quote decline/revision/approval, paused-work decisions, French mobile terms, report corrections, collection and access denial for unrelated accounts. English and French mobile screenshots were reviewed. CSS build and whitespace checks passed.

Artifacts: `target/e2e/20261117T104327Z-ae807e49/` contains the report, screenshots, traces, server log and `maven-repair-tests.log`. Repeat with `tests/e2e/test_repair_layout.py`; it shares the repair steps with the full journey. Two complete-journey attempts did not finish: the first stopped on an overly strict boolean-attribute assertion (corrected to check browser state), and the second timed out at an unrelated photo upload before reaching repairs. This is a successful scoped repair run, not a new complete browser or Maven regression baseline. Human participant results remain unreported.

## 2026-11-17: mobile listing hierarchy

On phone and tablet layouts (up to 1050px), asking price and availability appear immediately below the listing heading, followed by the photo, shop contact actions and sale description. Desktop retains the photo on the left and offer/contact panel on the right. The page renders one price and one set of actions, with a CSS layout that also works without JavaScript. English and French guides reflect the new order.

Verification: all 16 `ShopTests` and `HelpTests` passed. The focused Chrome listing journey passed all 7 steps: rendered-form publication; English/French layout at 320, 390, 768, 1024 and 1365px; keyboard and login destinations; JavaScript-free layout; reserved stock with a long price and no photo; sold stock with enquiry and booking actions hidden. No browser or server errors were recorded. The CSS build and `git diff --check` passed. The complete 27-step passport journey was not rerun for this scoped layout change.

Artifacts are in `target/e2e/20261117T091322Z-6efbaa27/`, including `report.md`, `result.json`, screenshots, traces, `server.log` and `maven-listing-help-tests.log`. Screenshots include `listing-en-390.png`, `listing-en-1365.png`, `listing-fr-390.png` and `listing-reserved-no-photo-fr-390.png`. Repeat with `tests/e2e/test_listing_layout.py`; see the [browser setup guide](../../tests/e2e/README.md). These automated layout checks are separate from participant observations.

## 2026-11-17: documentation audit

Updated both language versions of all seven public Help topics to match the current navigation, passport sections, shop/workshop paths and repair controls. Corrected the older claim that workshop visits had no calendar download or optional email reminder. Updated the README, documentation indexes and beta-session preparation status. Participant outcomes remain unreported.

Verification: all 5 `HelpTests` passed, covering source equality and downloads in both languages, rendering, guide links and access rules. All 88 relative documentation links checked resolve to existing files; English/French coverage matches across seven topics. `git diff --check` passed. No full application or browser regression was rerun for this documentation-only audit. A running app loads updated Help on its next restart; editing Markdown does not reload its cached guide catalog.

## 2026-11-16: shops, appointments and repair UI

The design pass adds public listing cards and asking-price/contact panels, clearer appointment proposals and response guidance, and repair quote summaries with stage-specific next steps. Supporting controls and cancellation are separated from the primary decisions. English and French core participant tasks and blank observation notes are ready; human sessions have not been run.

| Check | Result |
| --- | --- |
| Focused Maven suite (`ShopTests`, `AppointmentTests`, `AvailabilityTests`, `WorkshopJobTests`, `HelpTests`) | 53 passed; no failures, errors or skips |
| Appointment suite after the final layout refinement | 12 passed (these are included in the 53 focused tests, not additional unique tests) |
| Chromium full journey with additional UI checks | 27 steps passed; no recorded browser or server errors |
| CSS build and whitespace check | Passed |
| Human usability observations | Not yet collected |

The browser checks include public listing prices and contact actions at desktop, 1024px and 390px widths; participant-specific time response guidance; quote amount, scope and approval state; French mobile views; existing repair, additional-work, transfer and privacy boundaries. The browser app used a disposable in-memory database and shut down after the run. Screenshots were reviewed for layout and hierarchy.

Artifacts: `target/e2e/20261116T152421Z-8e83ad0d/` contains the report, result JSON, traces, screenshots, server log, `maven-focused-tests.log` and `maven-final-appointment-tests.log`. Key screenshots: `01c-appointment-approval.png`, `02f-public-shop-listing.png`, `02k-listing-mobile.png`, `02l-owner-quote.png`, `02m-owner-quote-mobile.png`. These generated artifacts are excluded from Git. Use the [three-role session kit](README.md), [English core tasks](en/core-journeys.md) and [French core tasks](fr/core-journeys.md) for the next human session.

The complete Maven suite below is the earlier baseline; it was not rerun for this scoped template and CSS pass.

## 2026-11-12: full regression baseline

Recorded on 2026-11-12 against the Tailwind/daisyUI interface, including vintage shops, workshop repairs and additional-work approvals. These are automated checks; human usability sessions have not yet been run.

| Check | Result |
| --- | --- |
| Full Maven regression suite | 333 passed; 0 failures; 0 errors; 1 skipped out of 334 tests |
| Chromium passport and vintage-shop journey (Google Chrome) | 27 steps passed |
| Browser errors recorded | 0 |
| Human usability sessions | Not yet run |

The skipped test is the optional Mailpit integration. SMTP delivery was not checked. The full suite includes private dashboard previews and participant-scoped tasks and visits, former-owner photo exclusion, vintage-shop publication, inventory, photos, prices and stock, contact and booking privacy, concurrency, existing notification-schema upgrades, workshop repairs, additional-work approvals, ownership transfers, and bilingual Help guides.

## Browser coverage

The journey used separate owner/shop-operator, buyer, luthier, administrator and anonymous browser sessions, normal password login and rendered forms. Its app ran on a temporary loopback port with an isolated in-memory database, then shut down.

- Passed: Start an isolated application and seed the standard demo accounts.
- Passed: Log in as two members and a luthier using separate browser sessions.
- Passed: Read public Markdown guides, follow guide links, download source and switch language.
- Passed: Publish the luthier workshop through its form.
- Passed: Luthier enables weekly availability and blocks a day off.
- Passed: Musician and luthier privately arrange and confirm an appointment with a counter-proposal.
- Passed: Owner creates an instrument with private notes, history and a real PNG upload.
- Passed: Review the redesigned dashboard at desktop, tablet and mobile widths, keyboard passport tabs, direct section links, mobile menu and JavaScript-free fallback.
- Passed: Upload a private invoice and certificate; both are private until explicitly selected.
- Passed: Manage personal labels, filter archived uploads, restore and delete an unused file.
- Passed: Vintage shop publishes an instrument with asking price and an explicit public photo while collection details stay private.
- Passed: Buyer contacts vintage shop about a listing and privately agrees a viewing with its operator.
- Passed: Shop adds a new instrument passport with price and manages reserved and sold stock.
- Passed: Owner requests an authenticity assessment; luthier receives only the selected request.
- Passed: Workshop records intake, revises a quote, receives approval and tracks work.
- Passed: Additional work pauses repair; owner refuses then approves revised terms without losing the original agreement.
- Passed: Luthier records an assessment and then a correction without replacing the first revision.
- Passed: Owner is notified that the instrument is ready and workshop records collection.
- Passed: Luthier keeps an invoice private and explicitly shares evidence with future report readers.
- Passed: Owner proposes a transfer; buyer opens the notification and sees only basic instrument details.
- Passed: Buyer accepts; the same instrument and both report revisions follow the passport.
- Passed: Shop listing disappears after ownership transfer while the original private enquiry stays accessible to its participants.
- Passed: Buyer downloads only the selected certificate; unselected and luthier invoices remain private.
- Passed: Buyer personal labels and archive preserve the original certificate and transfer evidence.
- Passed: Former owner loses collection access but retains their private archive and original photo.
- Passed: Check the buyer's mobile view, ownership dates and French controls.
- Passed: Cancellation releases a reserved slot and unblocking restores a working day.

## Vintage-shop safeguards

Only published shops and listings become public. Listings use explicit sale descriptions, asking prices and separately uploaded public photos; private collection notes, serial numbers, photos, documents and reports remain private. An operator can create an instrument passport or list one they own. Sold stock leaves the catalogue, and ownership transfer hides the former shop’s listing and public photo. A conversation preserves the listing name and asking price at the time of the enquiry and remains private after sale or unpublication.

The tests verify that two overlapping viewing confirmations cannot both succeed, two live listings for the same passport cannot be published simultaneously, and two first-time profile submissions cannot overwrite one another. Confirmed visits last 30 minutes. Time zones and daylight-saving validation are shared with workshop appointments, whose regression checks also pass.

## Workshop safeguards

The repair workflow preserves quote and approval history. Additional-work proposals pause repairs without replacing the current agreement. Approval applies only to the current proposal; refusal preserves the agreement and keeps work paused. The luthier can revise, cancel, or explicitly resume only the existing approved scope with an explanation. Progress, readiness and collection are blocked while paused. Existing H2 stage-enum upgrades and simultaneous approval versus revision are tested. Active repairs block ownership transfer even after a report has been signed.

## Review or repeat

Local artifacts are in `target/e2e/20261112T154757Z-ab80d2e4/`: `report.md`, `result.json`, screenshots, role-specific Playwright traces, `server.log` and `maven-regression.log`. Interface screenshots include `02h-dashboard-desktop.png`, `02i-dashboard-mobile.png`, `02j-passport-notes.png` and `08-buyer-mobile.png`. Shop screenshots include `02e-vintage-shop.png`, `02f-public-shop-listing.png` and `02g-shop-visit-mobile-fr.png`. Generated artifacts are excluded from Git; this document is the durable summary. To reproduce:

```sh
./mvnw -o test
.venv-e2e/bin/python tests/e2e/test_passport_journey.py --offline
```

This execution environment supplied an explicit Mockito Java agent because it restricts JVM self-attachment. The browser used the installed Google Chrome executable and required local process and loopback access. See the [browser setup guide](../../tests/e2e/README.md) for installation and isolation details.

## Human beta status

The [three-role session kit](README.md), [English tasks](en/tasks.md), [French tasks](fr/tasks.md), [synthetic files](fixtures/README.md) and [blank session notes](session-notes-template.md) are ready. No participant completion rates, timings or feedback have been reported here. Those observations must come from an actual session before drawing usability conclusions.
