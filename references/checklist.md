# Security and production-readiness checklist

Use one status per item: Covered, Partial, Gap, Not applicable, or Unverified. Cite evidence for every status. Applicability follows the application's users, data, features, integrations, and deployment model.

## Access, identity, and request safety

### HTTPS configuration

- Redirect HTTP to HTTPS, use TLS 1.2 or newer, enable HSTS where the host supports HSTS, and verify certificate renewal.
- Evidence: deployed redirect, TLS settings, response headers, certificate expiry monitoring.

### Authentication

- Use a maintained identity library or provider, protect account recovery, add multifactor authentication for sensitive accounts, and rate-limit credential attempts.
- Evidence: login and recovery tests, provider settings, failed-login behaviour.

### Password hashing

- Store passwords with Argon2id or bcrypt through a maintained library, unique salts, and current work factors. Keep plaintext passwords out of logs and databases.
- Evidence: library and parameters, migration plan, test account record shape with values redacted.

### Session management

- Use secure random session identifiers, `HttpOnly`, `Secure`, appropriate `SameSite`, expiry, rotation after login or privilege change, and logout invalidation where supported.
- Evidence: cookie attributes, expiry behaviour, logout test, session fixation test.

### Authorization

- Enforce permission checks on the server for every route, object, file, export, and background action. Test horizontal access between users and tenants.
- Evidence: route inventory, authorization tests, denied-request logs.

### Role-based access control

- Define roles and permissions around job functions, apply least privilege, review administrator access, and record privilege changes.
- Evidence: role matrix, administrator list review, audit log sample.
- Applicability: distinct roles, tenants, teams, administrators, or object owners.

### Input validation

- Validate type, length, range, format, and allowed values on the server. Bound file size, file type, decompression, pagination, and expensive operations.
- Evidence: schemas, boundary tests, rejected-input tests.

### Form validation

- Give clear client feedback and repeat validation on the server. Protect file uploads, rich text, URLs, and callback addresses.
- Evidence: form tests, server rejection tests, upload handling code.

### SQL injection protection

- Use parameterized queries or ORM query builders. Keep dynamic identifiers on an allowlist. Use least-privilege database credentials.
- Evidence: data-access code, injection regression tests, database role permissions.
- Applicability: SQL database or query language with injection risk.

### XSS protection

- Encode output for context, sanitize rich HTML with a maintained sanitizer, avoid unsafe DOM insertion, and deploy a tested Content Security Policy.
- Evidence: rendering code, sanitizer configuration, CSP header, stored and reflected XSS tests.

### CSRF protection

- Use SameSite cookies plus anti-CSRF tokens or origin checks for state-changing requests. Verify webhook and API authentication separately.
- Evidence: token or origin-check code, cross-site request test, cookie attributes.

## APIs, secrets, and dependencies

### API security

- Authenticate and authorize each endpoint, limit request size and rate, validate schemas, version contracts, and return safe errors.
- Evidence: endpoint inventory, auth tests, rate-limit tests, error samples.

### CORS configuration

- Allow named origins where cross-origin browser access serves a product need. Keep credentialed CORS away from wildcard origins.
- Evidence: deployed CORS headers, allowed-origin list, preflight tests.
- Applicability: browser clients on another origin call the API.

### Rate limiting

- Limit login, recovery, account creation, search, export, upload, messaging, and expensive endpoints by account, address, or another suitable key.
- Evidence: limits, storage backend, response behaviour, alert thresholds.

### Secret management

- Store secrets in a secret manager or host secret settings. Use least privilege, separate environments, rotation, expiry, and access logging.
- Evidence: secret inventory with values redacted, rotation record, access review.

### Environment variables

- Keep secret values out of client bundles and repositories. Document required variable names, validate configuration at startup, and fail closed on missing security settings.
- Evidence: example environment file with placeholder values, startup validation, client bundle scan.

### Dependency scanning

- Commit lockfiles, enable automated vulnerability alerts and update proposals, review transitive dependencies, and remove unused packages.
- Evidence: scanner settings, latest report, update history, exception record.

## Data and integrations

### Database permissions

- Use separate least-privilege accounts for application, migration, backup, and administration. Restrict network access and review row-level security where present.
- Evidence: role grants, network rules, row-level policy tests.
- Applicability: database or hosted data service.

### Data encryption

- Encrypt data in transit and at rest. Protect backups, exports, object storage, and sensitive fields according to risk. Manage keys separately from encrypted data.
- Evidence: TLS settings, storage encryption settings, key-management policy.

### Database indexing

- Index common filters, joins, sorting, uniqueness constraints, and tenant boundaries. Review slow queries and migration locking.
- Evidence: schema, query plans, slow-query log, migration test.
- Applicability: database with meaningful query volume or growth.

### Database backups

- Automate backups, encrypt backup storage, set retention, restrict access, and test restore into an isolated environment.
- Evidence: backup schedule, latest successful backup, restore-test record.
- Applicability: persistent application data.

### Webhook security

- Verify provider signatures with the raw request body, enforce timestamp tolerance, handle replay, use idempotency keys, and return safe errors.
- Evidence: signature code, replay test, duplicate-event test, provider settings.
- Applicability: inbound webhooks.

### Payment verification

- Confirm amount, currency, customer, order, and payment state on the server through the payment provider. Treat browser success pages as display state.
- Evidence: provider webhook handling, reconciliation report, refund and dispute tests.
- Applicability: payments, subscriptions, refunds, or stored payment methods.

## Operations and quality

### Error handling

- Return safe user messages, preserve correlation identifiers, handle timeouts and partial failures, and design retry behaviour around idempotency.
- Evidence: error catalogue, failure tests, user-facing samples.

### Error logging

- Log structured events with time, route, status, correlation identifier, and deployment version. Remove passwords, tokens, cookies, payment data, and unnecessary personal data.
- Evidence: log schema, redaction tests, retention settings, alert rules.

### Uptime monitoring

- Monitor public entry points and critical dependencies from outside the deployment. Alert an owner with runbook links.
- Evidence: monitor configuration, alert test, incident history.

### Performance monitoring

- Track latency, error rate, saturation, database time, queue depth, and client web vitals where users depend on responsiveness.
- Evidence: dashboards, budgets, alert thresholds, recent trend review.

### Security testing

- Test authentication, authorization, injection, XSS, CSRF, file handling, rate limits, secrets exposure, and security headers. Add specialist penetration testing according to risk.
- Evidence: test plan, findings, regression tests, retest record.

### Unit testing

- Cover business rules, validation, authorization helpers, calculations, and failure branches.
- Evidence: test command, coverage where useful, latest CI result.

### Integration testing

- Cover database, identity, storage, payment, email, queue, and third-party boundaries with controlled test services.
- Evidence: integration suite, test data strategy, latest CI result.

### End-to-end testing

- Cover critical user journeys in a real browser or device environment, including login, human check where present, payment, upload, and recovery paths.
- Evidence: journey list, browser matrix, latest run, failure artifacts with secrets removed.

### Load testing

- Test expected peak traffic, login bursts, expensive endpoints, database saturation, queue behaviour, and graceful degradation.
- Evidence: load profile, results, bottleneck fixes, capacity decision.
- Applicability: public traffic, campaigns, seasonal peaks, or expensive operations.

### CI/CD pipeline

- Run tests, dependency checks, secret scanning, build verification, and deployment checks before production release. Protect deployment credentials and branch rules.
- Evidence: workflow files, required checks, deployment log, credential scope.

### Staging environment

- Mirror production configuration with separate data and secrets. Test migrations, authentication, payments, webhooks, and human checks before release.
- Evidence: staging URL access control, configuration comparison, release checklist.

### Rollback strategy

- Keep the previous deploy restorable, design backward-compatible migrations, define rollback triggers, and rehearse the procedure.
- Evidence: retained deployments, rollback runbook, rehearsal record.

### Disaster recovery

- Define recovery time and recovery point objectives. Back up source, data, configuration, infrastructure definitions, and recovery instructions. Test restoration.
- Evidence: recovery plan, backup inventory, restore exercise, owner list.

## Product, privacy, and interface readiness

### Privacy policy

- Describe collected data, purpose, retention, sharing, cookies, analytics, user rights, and contact route in plain language.
- Evidence: published policy, data inventory, consent behaviour.
- Applicability: personal data, analytics, cookies, accounts, or marketing.

### Terms of service

- Define acceptable use, service limits, account responsibilities, payment terms, liability, and termination where a public service exists.
- Evidence: published terms, acceptance flow, legal review where risk warrants review.
- Applicability: public service, accounts, payments, user content, or commercial use.

### Account deletion

- Provide account deletion and data export where accounts exist. Cover backups, logs, payment records, legal retention, and confirmation.
- Evidence: deletion flow, export sample, retention schedule, completion test.
- Applicability: user accounts or identifiable user data.

### Caching

- Cache public static assets with versioned filenames. Keep authenticated, personal, payment, and token-bearing responses out of shared caches.
- Evidence: cache headers by route type, invalidation plan, private-response test.

### Pagination

- Bound page size, use stable ordering, protect cursor data, and test empty, first, last, and concurrent-update cases.
- Evidence: endpoint contract, maximum page size, pagination tests.
- Applicability: growing collections in APIs or interfaces.

### Lazy loading

- Load heavy routes, charts, maps, editors, and media when users need them. Keep critical content and controls available during loading.
- Evidence: bundle report, route loading behaviour, performance budget.

### Image optimization

- Resize images for display dimensions, use modern formats where supported, set dimensions, compress appropriately, and provide alt text.
- Evidence: image pipeline, page weight report, responsive image markup.

### Code optimization

- Measure before optimizing. Split large bundles, remove unused code, bound expensive computation, and protect server resources from unbounded work.
- Evidence: bundle report, profiles, performance budgets, regression tests.

### Loading states

- Show progress for slow actions, prevent duplicate submission, preserve user input during recoverable failure, and announce state changes accessibly.
- Evidence: interface states, duplicate-submit test, accessibility check.

### Empty states

- Explain empty results, first-use setup, filtered results, and permission-limited views with a clear next action.
- Evidence: empty-state screens, first-use test, filter reset behaviour.

### Mobile responsiveness

- Verify phone widths, touch targets, keyboard behaviour, orientation, safe areas, and slow-network behaviour in a real browser or device.
- Evidence: device matrix, screenshots, interaction tests.

### Cross-browser compatibility

- Test current Chromium, Firefox, and WebKit or Safari paths for critical journeys. Record supported browser versions.
- Evidence: browser matrix, end-to-end runs, known limitation list.

### Accessibility

- Provide semantic structure, labels, focus order, visible focus, contrast, keyboard operation, alt text, error identification, and reduced-motion respect.
- Evidence: automated accessibility scan, keyboard test, screen-reader spot check, contrast results.

### SEO optimization

- Provide descriptive titles, descriptions, canonical URLs, structured data where useful, sitemap, and crawl rules for public pages. Keep private applications out of search indexes.
- Evidence: metadata review, sitemap, robots rules, index coverage.
- Applicability: public discoverability serves the product.

## Crawler, AI training, and content-protection layers

Content protection works in layers. Each layer covers a different actor and carries a different strength.

### robots.txt crawler instructions

- Publish `robots.txt` at the site root with rules for named crawlers. Use the file to decline AI training and data-mining crawlers while allowing search crawlers where discoverability matters.
- Treat `robots.txt` as a crawler instruction standard. Compliant crawlers follow the rules. Malicious scrapers can ignore the file, and the file gives no access control.
- Keep private paths protected by authentication. A `Disallow` line can reveal path names, so sensitive routes require real access control.
- Evidence: live `robots.txt`, crawler list review date, search-console crawl status where available.
- Template: `templates/robots.txt`. Copy guide: `templates/README.md`.
- GitHub Pages scope: crawlers read the domain-root file in the root user-site or organization-site repository. A project-repository copy records policy and becomes operative for crawling when served from a domain root.

### ai.txt reservation

- Publish `ai.txt` at the site root where the owner reserves AI training and text and data mining rights. State the reservation, scope, rights holder, and permission contact in plain language.
- Treat `ai.txt` as an emerging reservation signal. Legal effect depends on jurisdiction, rights ownership, licence terms, and current standards adoption.
- Pair `ai.txt` with `robots.txt`, visible terms where appropriate, and a repository or site notice.
- Evidence: live `ai.txt`, matching notice text, permission contact.
- Template: `templates/ai.txt`. Copy guide: `templates/README.md`.
- GitHub scope: a repository copy records the reservation. Web-root placement gives crawlers the signal at the expected location.

### NOTICE.md and licence rights reservation

- Put `NOTICE.md` in every public repository where reuse and AI training require permission. State copyright holder, all-rights-reserved position, AI training and text and data mining reservation, third-party material terms, and permission contact.
- Include an express reservation for Article 4(3) of Directive (EU) 2019/790 where the owner wants that signal.
- Choose the repository licence deliberately. A permissive open-source licence grants reuse rights stated in that licence. A no-licence public repository leaves default copyright restrictions in place, subject to platform terms for viewing and forking.
- Keep third-party code, data, images, and text under their own licences. A repository notice covers material the owner holds rights to license or reserve.
- Evidence: `NOTICE.md`, licence file where one exists, third-party attribution inventory.
- Template: `templates/NOTICE.md`, with `{{YEAR}}`, `{{OWNER_NAME}}`, `{{PROJECT_NAME}}`, and `{{PERMISSION_CONTACT}}` placeholders. Licence guide: `templates/LICENSE-NOTICE.md`.
- GitHub source limit: the notice states rights. Public source, clones, forks, and raw files remain accessible under platform terms, subject to copyright and the notice.

### Bot management and human checks

- Use platform bot management, such as Cloudflare Bot Fight Mode, to challenge or block automated traffic according to site risk and false-positive tolerance.
- Use Cloudflare Turnstile or a comparable human check on login, account creation, forms, quiz starts, score submission, and abuse-prone endpoints.
- Verify human-check tokens on the server. Check success, hostname, action, and freshness. Fail closed on missing, stale, mismatched, or unavailable verification.
- Treat bot management and human checks as traffic controls. Authenticated users and determined scrapers can still copy content delivered to a browser.
- Turnstile cannot gate GitHub repository source, clones, forks, or raw files. Repository privacy and platform access controls govern source access.
- Evidence: bot-management settings, Turnstile widget hostnames, server verification code, failed-token tests, false-positive review.

### Access control for private material

- Put private applications, documents, data, and administrative routes behind authentication and authorization. Use per-person access where revocation and audit identity matter.
- Keep question banks, answer keys, scoring logic, private datasets, and secrets on the server where disclosure would defeat the control.
- Remember the client-copy limit: code and content delivered to an authorized browser can be saved by that user. Server-side delivery limits exposure to the data each session receives.
- Evidence: unauthenticated route tests, role tests, server-side data inventory, revocation test.

### Search and AI-answer discoverability tradeoff

- Allow search crawlers where employer, customer, or public discoverability matters.
- Decide separately for AI answer crawlers, AI training crawlers, dataset crawlers, and general scrapers. Each category carries a different benefit and reuse risk.
- Review crawler names and vendor documentation periodically. User-agent names and product purposes change.
- Measure the tradeoff through search impressions, referral traffic, crawl volume, and content-reuse concerns.
- Evidence: crawler policy table, review date, search performance record, owner decision.

### Crawler policy record

Record one row per crawler or category:

| Crawler or category | Purpose | Decision | Reason | Review date |
| --- | --- | --- | --- | --- |
| Search crawler | Indexing and referrals | Allow or decline | Discoverability value | Date |
| AI answer crawler | Answer generation with possible citation | Allow or decline | Referral value and reuse risk | Date |
| AI training crawler | Model training or dataset collection | Allow or decline | Rights reservation | Date |
| Unknown scraper | Unclassified automated access | Challenge, rate-limit, or block | Abuse and load risk | Date |

## Release decision

- **Ready:** Critical and high findings are closed, residual risks have owners, rollback works, and monitoring covers release failure.
- **Ready with accepted risks:** Named owners accept specific Partial or Gap items with review dates.
- **Hold:** Authentication, authorization, secret exposure, payment integrity, sensitive-data protection, backup restore, or another critical control remains open.
