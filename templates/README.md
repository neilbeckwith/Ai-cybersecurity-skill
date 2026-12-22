# Copy-ready protection templates

These files are ready to copy into another repository or website. Replace
every `{{PLACEHOLDER}}`, review the crawler list, and test the published
files after deployment.

| Template | Copy destination | Replace before use |
| --- | --- | --- |
| `robots.txt` | Website domain root: `/robots.txt` | `{{DOMAIN}}`, or delete the sitemap line |
| `ai.txt` | Website domain root: `/ai.txt` | `{{SITE_OR_PROJECT_NAME}}`, `{{OWNER_NAME}}`, `{{PERMISSION_CONTACT}}`, `{{DOMAIN}}`, `{{NOTICE_URL_OR_LOCATION}}` |
| `NOTICE.md` | Repository root: `NOTICE.md` | `{{YEAR}}`, `{{OWNER_NAME}}`, `{{PROJECT_NAME}}`, `{{PERMISSION_CONTACT}}` |
| `LICENSE-NOTICE.md` | Read before choosing a licence file | Owner licence decision |
| `audit-report.md` | Audit working folder | Target application evidence |

Example copy commands from this repository root:

```bash
cp templates/NOTICE.md /path/to/your-repository/NOTICE.md
cp templates/robots.txt /path/to/your-website-root/robots.txt
cp templates/ai.txt /path/to/your-website-root/ai.txt
```

## What each layer does

- `NOTICE.md` states copyright, reuse, AI training, and text and data
  mining rights in the repository. The reservation applies to repository
  contents as a rights notice.
- `robots.txt` instructs compliant web crawlers where served from a
  website domain root. Search can stay allowed while named AI training
  and data-mining crawlers are declined.
- `ai.txt` states the AI training and text and data mining reservation
  where served from a website domain root. Adoption and legal effect vary
  by crawler, jurisdiction, rights ownership, and licence terms.
- Bot management and Turnstile control traffic to websites and endpoints.
  Server-side Turnstile verification protects forms, login, and other
  actions. Turnstile cannot gate GitHub repository source, clones, forks,
  or raw files.
- Authentication and authorization protect private material. Public
  repository source stays downloadable under platform terms, subject to
  copyright and the rights notice.

## GitHub Pages scope

GitHub Pages project sites sit under a shared domain such as
`https://OWNER.github.io/PROJECT/`. Crawlers read `robots.txt` from the
domain root, `https://OWNER.github.io/robots.txt`, so the root user-site
or organization-site repository carries the operative Pages crawler file.
A `robots.txt` inside a project repository records policy and becomes
operative for crawling when served from a domain root. The same placement
rule applies to `ai.txt` as a web-root reservation signal.

## Search discoverability

The template allows general search crawling and declines named AI training
and data-mining crawlers. Decide AI answer crawlers separately because
answer generation, citation, referral traffic, and reuse risk differ from
search indexing and model training.
