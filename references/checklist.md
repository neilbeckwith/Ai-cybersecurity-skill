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
- Protect staging and every preview surface under the non-production and preview surface hardening section below, with synthetic data, separated secrets, and production-equivalent access control.
- Evidence: staging URL access control, configuration comparison, release checklist, non-production surface inventory.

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

## Non-production and preview surface hardening

Staging, development, QA, and pull-request preview sites carry the same
code, routes, and often the same data shape as production, usually with
weaker access control. Attackers gain a softer target with production
value. Cloudflare's December 2026 account, drawn from its Cloudforce
One incident response and threat intelligence teams tracking activity
across several environments, sectors, and geographies, describes one
anonymized recent compromise in sequence: the production perimeter
held against common probes, numbered pull-request preview URLs were
enumerated until live previews answered, the same backend answered on
an unprotected default platform hostname beside the protected custom
domain, and a valid API token then gave hours of account access. One
anonymized case from a vendor source shows an attack path rather than
a measured rate. The path is the actionable part: every
non-production surface needs production-grade protection, synthetic
data, separated secrets, and a short lifetime.

Apply this section to every environment beside production: staging,
development, QA, branch and pull-request previews, and default platform
hostnames such as `*.pages.dev`, `*.workers.dev`, `*.vercel.app`
preview URLs, Netlify preview and branch deploys, and GitHub Pages
sites. Mark an item Not applicable only after the inventory below shows
the surface class stays absent.

### Non-production surface inventory

- List every reachable surface: production domains, staging and QA
  hosts, branch and pull-request preview URL patterns, default platform
  hostnames, legacy workers and functions, old deployment URLs, and
  forgotten APIs. Record owner, purpose, data class, access control,
  and expiry for each entry.
- Sweep platform consoles and APIs for deployments, workers, functions,
  environments, and tokens, because memory misses surfaces created
  during experiments, migrations, and incident fixes.
- Evidence: dated inventory table, platform deployment and worker
  listings, DNS record review, and a disposition for every entry: keep
  with protection, redirect to production, authenticate, or delete.

### Production-equivalent protection on previews

- Put authentication in front of every non-production surface holding
  real code paths, data, or credentials: identity-aware access control
  such as Cloudflare Access, platform SSO protection, or a server-side
  password gate with rate limiting and a human check.
- Cover preview wildcard patterns as well as named staging hosts.
  Access policies need entries for the production hostname and the
  preview hostname pattern, for example `*.pages.dev` beside the custom
  domain.
- Fail closed. A preview missing a required secret, identity provider,
  or human-check key refuses login rather than serving the application.
- Evidence: unauthenticated request to a preview URL returns a login
  redirect or 401/403, access policy listing with named people or
  groups, and a successful authorized login test.

### Synthetic data and credentials in non-production

- Seed staging, QA, and previews with synthetic or anonymized data.
  Cloned production databases, production backups, real user records,
  and real payment data stay out of non-production environments.
- Issue separate test credentials for every external service. Production
  API keys, production database credentials, and production signing
  secrets stay out of preview configuration.
- Scrub logs, error reports, analytics, and support inboxes copied into
  test environments with the same rule.
- Evidence: seed-data source, environment variable names with values
  redacted, database account list per environment, and a scan showing
  production credential names stay absent from preview settings.

### Separated preview and production secrets

- Give preview and production separate values for every gate password,
  session secret, shared service secret, and signing key. A leaked
  preview secret then grants access to preview only.
- Separate shared secrets per site as well as per environment, so one
  site compromise stays contained to that site.
- Revoke automation protection-bypass secrets after use and keep the
  resting count at zero where the platform allows. Verification tools
  can mint fresh bypass secrets, so recheck the count after every
  verification run.
- Evidence: secret inventory by name, scope, and environment with values
  redacted; bypass-secret count; rotation record after any exposure.

### Preview deployment pruning and expiry

- Prune old preview and rollback deployments to a small named set:
  current production plus the rollback candidates the team actually
  uses. Every retained deployment keeps serving old code with its
  deployment-time environment snapshot.
- Set preview expiry where the platform supports expiry, and delete
  branch previews when the branch merges or closes.
- Blank or delete fallback and mirror deployments after a migration.
  A forgotten fallback holding an old copy of a private application
  stays reachable long after production moves.
- Evidence: deployment list before and after pruning with counts,
  retained deployment identifiers, deleted deployment URL returning
  404, and expiry settings.

### Default hostname control

- Redirect default platform hostnames to the custom domain where the
  site is public, for example `*.pages.dev` mirrors returning a 301 to
  the production domain with path and query preserved.
- Disable default hostnames for private workers and APIs, for example
  turning off `workers.dev` for an internal mailer or service worker
  reached through service bindings.
- Keep preview URLs disabled on workers and functions serving only
  production traffic.
- Evidence: live request to each default hostname showing redirect,
  404, or authentication challenge; worker settings showing preview
  URLs disabled.

### Crawler and bot protection on non-production

- Apply bot management and AI-training crawler blocking to staging and
  preview zones with the same policy as production, and keep
  non-production hosts out of search indexes with authentication first
  and `noindex` as a secondary signal.
- Challenge automated traffic on login, form, quiz, and expensive API
  routes in every environment.
- Evidence: bot-management settings per zone or project, crawler policy
  record, and a non-browser request receiving a challenge or block
  response.

### Rate limiting on every environment

- Rate-limit login attempts, form submissions, quiz starts, password
  recovery, and expensive endpoints in preview and staging with limits
  at or below production values.
- Return a clear 429 response past the limit and alert on sustained
  limiting, because preview abuse often precedes production abuse.
- Evidence: limit configuration, a controlled burst test or platform
  rule listing, and log lines showing limited requests.

### Security header and CSP parity

- Serve the same Content Security Policy and security headers in
  staging and preview as production: CSP in enforcing mode after a
  report-only trial, `X-Content-Type-Options`, `Referrer-Policy`,
  `Permissions-Policy`, and frame protection.
- Inventory external origins before enforcing CSP so human checks,
  analytics, and map tiles keep working under the policy.
- Evidence: response headers from production and one preview URL side
  by side, CSP violation report review, and a browser render under the
  enforcing policy.

### Human-check hostname allowlists

- List exact production hostnames on every Turnstile or comparable
  human-check widget. Preview and default platform hostnames stay off
  the allowlist, so tokens minted on a preview cannot replay against
  production.
- Verify token hostname, action, and freshness on the server, with
  hostname fallbacks in code matching the allowlist exactly.
- Evidence: widget hostname listing, server verification code, and a
  bad-token request returning 403 on each protected route.

### Database and data retention

- Set retention for every stored record class: form messages, score
  submissions, sessions, logs, and backups each carry a deletion age,
  with aggregate counts kept only where records hold no personal data.
- Run retention in code on a schedule or opportunistically on writes,
  and test the deletion path with aged test rows.
- Apply the same retention to preview databases, and delete preview
  databases with their deployments.
- Evidence: retention table by record class, deletion code or job,
  aged-row test result, and current row counts.

### Legacy worker, function, and token removal

- Delete legacy workers, functions, and routes after migrations, and
  verify the old URLs return 404. Save public page copies before
  deletion where the content matters.
- Remove unused secrets from production configuration, including guest
  login credentials and retired session secrets left by earlier designs.
- Inventory API tokens across providers: owner, scope, expiry, and last
  use. Delete stale tokens, prefer expiring tokens, enable two-factor
  authentication on every provider account, and verify the final token
  list contains only current credentials.
- Evidence: worker and function listing after cleanup, 404 checks on
  retired URLs, secret-name inventory, token list with expiry dates,
  and two-factor status per provider.

### CI workflow pinning and restricted Actions

- Restrict workflow actions to an allowlist, GitHub-owned actions as
  the default, with third-party actions admitted by explicit pattern
  after review.
- Pin every action to a full commit SHA with a version comment, and
  require SHA pinning in repository settings where workflows exist.
  Check internal dependencies of pinned actions, because a pinned
  upload action can still call an unpinned internal action and fail
  setup under enforcement.
- Disable Actions entirely on repositories with no workflows and no
  Pages deployment, keep default workflow token permissions read-only,
  and delete stale deployment environments left by disabled Pages
  sites.
- Add concurrency cancellation and dependency caching so rapid pushes
  cancel superseded runs instead of mailing a failure per commit.
- Evidence: Actions permission settings per repository, workflow files
  with SHA pins, a green run on the pinned commit, and one real
  deployment per site pattern after any settings change.

### Branch protection

- Protect the default branch on public repositories: block force
  pushes and branch deletion, enforce the rules for administrators,
  and add required reviews or status checks where team size supports
  the friction.
- Confirm the normal push, pull-request, and dependency-update flows
  still work under the protection settings.
- Evidence: branch protection settings, a direct push or merged pull
  request landing under the rules, and a blocked force-push test where
  safe to run.

### Vulnerability alerts and private reporting

- Enable vulnerability alerts and automated security updates on every
  repository, public and private.
- Enable private vulnerability reporting on public repositories so
  researchers reach the owner without a public issue.
- Triage alerts on a schedule and record exceptions with review dates.
- Evidence: alert settings per repository, open alert count, and
  private reporting status.

### Verification that proves each check

- Prove protection with live requests, not settings screens alone:
  unauthenticated preview request challenged, deleted deployment and
  legacy worker URLs returning 404, default hostnames redirecting or
  disabled, bad human-check token returning 403, non-browser request
  challenged, and production roots returning 200 with correct content.
- Compare file manifests before and after redeploys so hardening
  changes drop zero files, and confirm held or staged content stays
  held.
- Recheck continuous integration and every Pages or preview deployment
  after settings changes, including internal action dependencies, and
  read failed run logs through the API instead of re-dispatching a
  failing workflow for diagnosis.
- Record residual human checks plainly, such as a real form submission
  or phone login, where automated verification stops short.
- Evidence: dated verification log with request, expected result, and
  observed result per surface; manifest comparison; workflow run
  outcomes.

### Worked example: December 2026 cleanup

A personal-site and application estate applied this section in one
cleanup pass, recorded here in generic terms:

- Legacy workers deleted and verified 404; remaining workers limited to
  a quiz gateway and an internal mailer with its default hostname
  disabled and preview URLs off.
- Shared service secret split per site, legacy shared value deleted
  after redeployment, unused guest-login secrets removed, and preview
  and production gate secrets separated with fresh preview values.
- Human-check widget hostnames trimmed to production domains, preview
  hostnames removed, and bad-token requests verified at 403.
- Preview deployments pruned from 28 to 3 by platform deployment listing count before and after, automation bypass secrets
  revoked to a resting count of zero, and a blanked fallback deployment
  left returning an authentication challenge with old copies deleted.
- Private applications verified behind identity-aware access on
  production and preview hostname patterns; public default hostnames
  redirect to custom domains.
- Rate limiting added to a public gateway, bot and crawler protection
  aligned across all zones, CSP moved from report-only to enforcing on
  public sites, and database retention coded by record class.
- Repository estate hardened in the same pass: Actions restricted or
  disabled per repository need, workflow actions pinned to full SHAs
  with enforcement, stale deployment environments deleted,
  vulnerability alerts and automated security updates enabled
  everywhere, private vulnerability reporting enabled on public
  repositories, and default-branch protection blocking force pushes
  and deletion.
- Stale provider token deleted and two-factor authentication enabled,
  verified read-only after the account owner completed the dashboard
  steps.
- Verification closed the loop: live roots, redirects, 404s, access
  challenges, header checks, manifest comparisons, and green workflow
  runs recorded per surface, with phone submission checks named as the
  residual human step.

## Release decision

- **Ready:** Critical and high findings are closed, residual risks have owners, rollback works, and monitoring covers release failure.
- **Ready with accepted risks:** Named owners accept specific Partial or Gap items with review dates.
- **Hold:** Authentication, authorization, secret exposure, payment integrity, sensitive-data protection, backup restore, or another critical control remains open.
