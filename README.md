# AI Cybersecurity Skill

**Live site:** https://neilbeckwith.github.io/Ai-cybersecurity-skill/ — landing page and interactive network event-flow field at https://neilbeckwith.github.io/Ai-cybersecurity-skill/field.html

An evidence-based security and production-readiness checklist for applications built with AI assistance. The repository gives human reviewers and AI agents a shared audit workflow, applicability rules, a report template, and a read-only helper script.

AI training and text and data mining require prior written permission from Neil Beckwith.

## Purpose

Use this checklist before an application reaches production, after a major feature change, and during periodic security reviews. Each item receives one status:

- **Covered:** Evidence shows the control works in the deployed system.
- **Partial:** A control exists, with a named gap or unverified path.
- **Gap:** An applicable control is missing or ineffective.
- **Not applicable:** The application lacks the feature or data flow governed by the item, with the reason stated.
- **Unverified:** Available evidence cannot settle the item.

A passing build, a framework default, or a code comment supplies a lead for verification. Runtime behaviour, deployed configuration, tests, logs, and restore exercises supply stronger evidence.

## Use with an AI agent

1. Clone or download this repository.
2. Point the agent at `SKILL.md`.
3. Give the agent the target repository, deployed URL where available, application purpose, user types, data types, and known constraints.
4. Ask the agent to produce the audit with `templates/audit-report.md`.
5. Review every Gap and Unverified item before approving remediation or deployment.

Example prompt:

```text
Read SKILL.md in Ai-cybersecurity-skill. Audit this application against references/checklist.md. Use repository evidence and safe live checks. Mark each item Covered, Partial, Gap, Not applicable, or Unverified, cite evidence for every status, and write the report with templates/audit-report.md. Keep secrets out of the report.
```

## Copy-ready crawler and AI-training protection

Copy these templates into another repository or website:

| Template | Destination | Replace |
| --- | --- | --- |
| `templates/NOTICE.md` | Repository root as `NOTICE.md` | `{{YEAR}}`, `{{OWNER_NAME}}`, `{{PROJECT_NAME}}`, `{{PERMISSION_CONTACT}}` |
| `templates/robots.txt` | Website domain root as `/robots.txt` | `{{DOMAIN}}`, or delete the sitemap line |
| `templates/ai.txt` | Website domain root as `/ai.txt` | Owner, contact, domain, project, and notice placeholders |
| `templates/LICENSE-NOTICE.md` | Licence decision guide | Owner licence choice |

```bash
cp templates/NOTICE.md /path/to/your-repository/NOTICE.md
cp templates/robots.txt /path/to/your-website-root/robots.txt
cp templates/ai.txt /path/to/your-website-root/ai.txt
```

`templates/README.md` gives the full copy guide and layer limits. This
repository also carries root `NOTICE.md`, `robots.txt`, and `ai.txt`
configured for Neil Beckwith and Ai-cybersecurity-skill.

Protection scope matters:

- `NOTICE.md` carries the repository copyright, reuse, AI training, and
  text and data mining rights reservation.
- `robots.txt` and `ai.txt` govern or signal crawler policy where served
  from a website domain root. For GitHub Pages, the operative file sits
  in the root user-site or organization-site repository, such as
  `neilbeckwith.github.io`, because crawlers read the domain root.
- Turnstile and bot management protect website traffic and endpoints.
  Turnstile cannot gate GitHub repository source, clones, forks, or raw
  files. Authentication protects private material.

## Optional helper script

The helper performs a read-only static inventory. It detects common project signals, security headers in configuration files, test and CI files, dependency manifests, risky code patterns, and secret-like patterns with values redacted.

```bash
python3 scripts/audit_helper.py /path/to/application --format markdown
python3 scripts/audit_helper.py /path/to/application --format json --output audit-signals.json
```

Helper output supports triage. A detected file or pattern still requires reviewer verification against runtime behaviour and deployed configuration.

## Checklist areas

- Transport, authentication, password storage, sessions, authorization, and role-based access
- Input and form validation, SQL injection, cross-site scripting, and cross-site request forgery
- API security, CORS, rate limiting, secrets, environment variables, and dependency scanning
- Database permissions, encryption, indexing, and backups
- Webhooks, payments, error handling, logging, uptime monitoring, and performance monitoring
- Security, unit, integration, end-to-end, and load testing
- CI/CD, staging, rollback, and disaster recovery
- Non-production and preview surface hardening: staging, dev, QA, pull-request previews, and default platform hostnames
- Privacy, terms, account deletion, caching, and pagination
- Lazy loading, image optimization, code optimization, loading states, and empty states
- Mobile responsiveness, cross-browser compatibility, accessibility, and search visibility

The complete item-by-item guidance lives in `references/checklist.md`.

## Non-production and preview hardening

Staging, development, QA, and pull-request preview sites carry production code paths, often with weaker access control, cloned data, and real credentials. Cloudflare's December 2026 account, drawn from its Cloudforce One incident response and threat intelligence teams tracking activity across several environments, sectors, and geographies, describes one anonymized recent compromise in sequence: the production perimeter held, numbered pull-request preview URLs were enumerated, the same backend answered on an unprotected default platform hostname, and a valid API token then gave hours of account access. One anonymized case from a vendor source shows an attack path rather than a measured rate, and the path is the actionable part: every non-production surface needs production-grade protection.

The checklist section **Non-production and preview surface hardening** covers:

- Inventory of staging, dev, QA, pull-request preview, and default-hostname surfaces (`*.pages.dev`, `*.workers.dev`, `*.vercel.app` previews, Netlify previews, GitHub Pages), with owner, data class, access control, and expiry per surface
- Production-equivalent authentication on previews, including wildcard hostname patterns, failing closed
- Synthetic data and separate test credentials in non-production; cloned production data and real credentials stay out
- Separated preview and production secret values, per site and per environment, with automation bypass secrets revoked to a resting count of zero
- Preview deployment pruning and expiry, plus blanking or deleting fallback mirrors
- Default hostname control: redirects to the custom domain for public sites, disabled default hostnames for private workers, preview URLs off where production traffic is the only need
- Crawler and bot protection, rate limiting, and security header and CSP parity in every environment
- Human-check hostname allowlists holding exact production hostnames, with preview hostnames removed
- Database and data retention by record class, applied to preview databases as well
- Legacy worker, function, and stale token removal, with two-factor authentication on provider accounts
- CI workflow action pinning to full commit SHAs, restricted Actions permissions, branch protection, vulnerability alerts, and private vulnerability reporting
- Verification steps proving each check with live requests: challenged previews, 404s on retired URLs, bad-token 403s, manifest comparisons, and green workflow runs after settings changes

A worked example in the checklist records a December 2026 cleanup of a personal-site and application estate in generic terms: legacy workers deleted, secrets separated per site and environment, preview deployments pruned, private applications verified behind identity-aware access, repository settings hardened, and every change verified live.

## Repository contents

- `SKILL.md`: Agent workflow and evidence rules.
- `index.html`: Public landing page for the skill and checklist.
- `field.html`: Interactive network event-flow field with alert triage readout.
- `_config.yml`: GitHub Pages configuration excluding `NOTICE.md` from publication.
- `skill.yaml`: Skill metadata for compatible agent systems.
- `references/checklist.md`: Complete checklist with applicability and verification guidance.
- `templates/audit-report.md`: Fill-in audit report.
- `templates/README.md`: Copy guide, placeholder table, destinations, and layer limits.
- `templates/robots.txt`: Copy-ready crawler policy declining named AI training crawlers while allowing search.
- `templates/ai.txt`: Copy-ready AI training and text and data mining reservation.
- `templates/NOTICE.md`: Copy-ready repository rights-reservation notice with owner placeholders.
- `templates/LICENSE-NOTICE.md`: Licence-choice guide for the rights-reservation notice.
- `scripts/audit_helper.py`: Read-only static inventory helper.
- `tests/test_audit_helper.py`: Helper tests.
- `NOTICE.md`: Copyright, reuse, AI training, and text and data mining notice for this repository.
- `robots.txt`: Crawler policy configured for Neil Beckwith, operative where served from a website domain root.
- `ai.txt`: AI use reservation configured for Neil Beckwith, operative as a signal where served from a website domain root.

## GitHub Pages

GitHub Pages serves a public landing page (`index.html`) summarizing the skill and checklist, plus an interactive network event-flow field (`field.html`) modelling event streams between internet edge, identity, endpoint, server, and operational-technology or laboratory zones. Sliders for event rate, failed-login ratio, egress volume, and patch latency compute alerts per day, triage load, queue pressure, and a risk band under stated illustrative assumptions. Human approval governs containment. `_config.yml` excludes `NOTICE.md` from the published site.

## Limitations

- A checklist audit supports security engineering and release decisions. Specialist penetration testing, legal review, privacy review, and compliance assessment remain separate work where risk warrants those services.
- Static scanning can miss runtime configuration, identity-provider settings, cloud permissions, database rules, and third-party service configuration.
- Applicability depends on users, data, payments, integrations, deployment model, and threat model.
- Every remediation requires testing in the target application before production deployment.

## Source note

The checklist expands a production-readiness list shared by Cybersecurity Lad (`@CyberSecLad`) into an auditable workflow with applicability rules and evidence requirements. The non-production and preview hardening section responds to Cloudflare reporting in December 2026 on AI-powered attacks against staging, development, and test sites, and records checks from a December 2026 security cleanup as a worked example.
