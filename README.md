# Zodiac Esports

## Description

Established in 2024, Zodiac Esports is an esports organization and community. This
responsive website showcases its Overwatch and VALORANT rosters. It combines team profiles, news, match schedules,
merchandise, and a customer loyalty program called **Stars**.

## Features

- Flagship and academy team rosters for Overwatch and VALORANT.
- Animated zodiac constellations with selectable player stars.
- Player and staff profiles that open in place, with photos, biographies, and social icons.
- Homepage announcements and a star-themed events timeline with FACEIT match updates.
- Official merchandise store with product variants, a persistent shopping bag, and Shopify checkout.
- Shopify customer accounts and the Stars loyalty program with five membership tiers.
- Rewards earning, redemption, and purchase history.
- Content editing with image uploads, drafts, review, and publishing.
- Responsive layouts, keyboard navigation, and reduced-motion support.

## Implementation stack

| Area | Implementation |
| --- | --- |
| Frontend | Next.js App Router, React, strict TypeScript, CSS, and static export |
| Content | JSON, local image assets, and Decap CMS |
| Pages and profiles | React Server Components rendered from JSON during the Next.js build |
| Match schedules | FACEIT Data API and scheduled synchronization |
| Commerce | Shopify Storefront API, hosted checkout, and Shop Pay |
| Customer authentication | Shopify Customer Account API with OAuth and PKCE |
| Backend | Python AWS Lambda functions behind Amazon API Gateway |
| Rewards storage | Amazon DynamoDB with transactional updates and Streams |
| Background processing | Amazon SQS with retries and dead-letter queues |
| Secrets and monitoring | AWS Secrets Manager and Amazon CloudWatch |
| Infrastructure | AWS SAM and CloudFormation |
| Hosting and automation | AWS Amplify Hosting, GitHub, and GitHub Actions; an existing GitHub Pages workflow remains for migration |
| Validation | TypeScript checks, Python unittest, Moto AWS mocks, Node.js checks, Playwright browser checks, and CloudFormation linting |


## Repository layout and maintenance

- `app/`, `components/`, and `lib/` contain Next.js routes, presentation, and shared logic.
  `lib/content.ts` holds typed CMS imports; `lib/page-catalog.cjs` is also used by Node build scripts.
- `data/` contains CMS collections and service configuration. These remain separate because
  the editor, browser scripts, and schedule importer address them by filename.
- `assets/uploads/` contains user uploads. Cleanup must not modify, rename, or delete them.
- `assets/constellations/points.json` holds all team star samples, including snake and stallion.
  See that directory's README for source artwork and regeneration commands.
- `css/` contains shared styles, typography, fonts, and commerce styles. `app/motion.css`
  contains Next-managed animation styles. Their loading order is intentional.
- `js/` contains standalone commerce scripts. Authentication is shared by store and account
  pages, which intentionally use full-document navigation.
- `admin/`, `backend/`, and `.github/workflows/` are separate CMS, AWS, and deployment entry points.
- `scripts/` contains build utilities, content checks, browser checks, and artwork generators.
  Browser checks share local export-server setup through `browser_support.py`.

Build with `npm run build`, then run `python scripts/check_site.py` to check all exported pages
and local links. The Node checks are `check_content.cjs`, `check_events.cjs`, `check_store.cjs`,
`check_account.cjs`, and `check_editor.cjs`; invoke each with `node scripts/<filename>`.
Run Python unit suites with `python -m unittest discover -s scripts -p 'test_*.py'` and
`python -m unittest discover -s backend -p 'test_*.py'`.

Optional browser checks require Playwright and Microsoft Edge. From the repository root, run
`python scripts/check_next.py`, `python scripts/check_design.py`,
`python scripts/check_home_motion.py`, and `python scripts/check_team_motion.py`.
`python scripts/check_browser.py` covers mocked account interactions and the Decap login screen;
`ZODIAC_CMS_BUNDLE` can point to a local Decap bundle. All browser checks accept
`ZODIAC_TEST_URL` to use an existing server instead of starting one.

### Cleanup audit

The audit covered tracked and untracked project files, source references, CMS collections,
stylesheet selectors, artwork generators, test utilities, and deployment entry points.
No exact duplicate files were found outside uploads, and all React components had consumers.
The cleanup consolidated the typed content registry, team star data, and three team sampling
commands; shared five browser checks' server setup; and removed retired roster/layout styles
and unused constellation variants. Generator output was compared with the original commands.

Both banner star datasets are retained: homepage and commerce artwork use different densities.
Font files cover different families and Unicode subsets; their licenses are retained.
Source constellation PNGs support regeneration. AWS and GitHub Pages workflows are retained
because hosting selection is configurable. Ignored build outputs, Python environments,
dependency folders, and local documents are left intact. Uploaded assets are verified by
SHA-256 before and after cleanup.
