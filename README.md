<h1 align="center">WordPress Content Skills</h1>

<p align="center">
  <strong>Turn a content brief into a sourced, reviewed WordPress article.</strong><br>
  Research, drafting, fact-checking, SEO / GEO review, human editing, and a package with explicit editorial and technical status.
</p>

<p align="center">
  <a href="https://github.com/METAXGTSEOSEM/wordpress-content-skills/releases">
    <img src="https://img.shields.io/github/v/release/METAXGTSEOSEM/wordpress-content-skills?display_name=tag&sort=semver" alt="Release">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/github/license/METAXGTSEOSEM/wordpress-content-skills" alt="License: MIT">
  </a>
  <a href="https://github.com/METAXGTSEOSEM/wordpress-content-skills/actions/workflows/validate.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/METAXGTSEOSEM/wordpress-content-skills/validate.yml?branch=main&label=validate" alt="Validate">
  </a>
</p>

<p align="center">
  <strong>Latest:</strong> v1.5.0 — audience, cluster and keyword planning
</p>

<p align="center">
  <a href="#quickstart">Quickstart</a> ·
  <a href="#cluster-planning">Cluster planning</a> ·
  <a href="examples/project-management-tool-article/README.md">See a full example</a> ·
  <a href="#workflow-catalog">Workflows</a> ·
  <a href="#installation">Install</a> ·
  <a href="docs/compatibility.md">Compatibility</a> ·
  <a href="docs/faq.md">FAQ</a> ·
  <a href="docs/quality-gates.md">Quality gates</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

<p align="center">
  <strong>⭐ Star this repository</strong> to follow releases, or share it with
  WordPress, SEO and GEO people who write a lot of product-led content.
</p>

<p align="center">
  <img src="docs/assets/cover.svg" alt="WordPress Content Skills. Articles available; product pages, case studies, and UI/UX planned." width="1200">
</p>

---
WordPress Content Skills provides evidence-based article writing and review for
WordPress websites. The released article workflow covers research, drafting,
fact-checking, SEO content review, and generative engine optimization (GEO) /
AI search considerations.

Product pages are available as a standalone preview module on main.
Case studies and full UI/UX implementation remain planned
as separate modules. Existing-page experience review and
category optimization are supported within the current
three installable Skills.

**Current release:** `1.5.0` · **Available modules:** `3` · **License:** MIT

**Global Benchmark Library:** [Browse all benchmark websites](shared/benchmarks/BENCHMARK-WEBSITES.md) | [CSV registry](shared/benchmarks/benchmark-registry.csv)


The `cluster-architecture` module is available on `main` as a `0.5.0` preview.
The `independent-site-product-page` module is available on `main` as a `0.8.0` preview, based on Product Page Workflow V3.3.
The latest tagged release is still `v1.5.0`.

**Repository:** [METAXGTSEOSEM/wordpress-content-skills](https://github.com/METAXGTSEOSEM/wordpress-content-skills).
The article Skill keeps its existing ID, `independent-site-article`, and is now
version `1.8.0`.

The workflow produces a manuscript, cluster and keyword plans, an SEO/GEO
delivery sheet, an image plan and WordPress publishing fields. It runs in a
compatible agent host; it is not a WordPress plugin. CMS access and publishing
authorization are separate.

## What you get

- A researched, evidence-based draft in the requested language.
- A visible review decision: `PASS`, `REWORK` or `BLOCKED`.
- Source and claim records, including missing evidence.
- A cluster map, keyword plan and cannibalization check.
- A recent-article differentiation check and a rolling style-ledger template.
- H1, SEO title, meta description, slug, excerpt, image notes and internal-link
  suggestions.
- A length range set before drafting, with English word count or Chinese character count, actual length and variance, not a fixed quota.
- An image plan with purpose, placement, caption, alt text and rights status.
- A WordPress field pack and publishing checklist.
- A separate technical status: `TECH_PASS`, `TECH_REWORK` or `TECH_NOT_CHECKED`.

`PASS` confirms the editorial workflow completed. It does not mean the page has
been published, indexed, ranked or cited by an AI search service.

## Choose the article type

The Skill selects one primary content type before outlining. The type sets the
reader's job, required sections, evidence priorities, CTA and review gate. It
does not set a fixed word count or keyword density.

| Type | Reader question | What the article must do |
| --- | --- | --- |
| Awareness / education | What is it? | Define the topic, categories and fit before selling. |
| Selection / buying guide | How do I choose? | Turn the decision into criteria, trade-offs and a usable shortlist. |
| Comparison / alternative | X or Y? | Compare like-for-like and state which scenario fits which option. |
| Specification / standard | What must it meet? | State units, versions, test methods and unresolved values. |
| Application / scenario | Is it right for my situation? | Test the option against real constraints and permitted evidence. |
| Troubleshooting / process | How do I diagnose or solve it? | Separate symptoms, causes, checks and safety escalation. |
| Certification / compliance | What does compliance require? | Explain scope, jurisdiction, documents and limits. |
| Procurement / cooperation | How do I buy or qualify a supplier? | Clarify the model, information request and approved commercial terms. |

See [content types and article frameworks](skills/independent-site-article/references/content-types.md)
for required sections, type-specific review gates and guardrails. If the brief
does not name a type, the Skill infers one from the reader's decision stage and
records the assumption.

## Audience, cluster and keyword checks

- The opening and CTA follow the primary reader's role and decision authority;
  procurement, owners and engineers do not get the same article.
- The page must have one cluster role, one primary intent and one focus keyword;
  existing URLs are checked for cannibalization before a new target is assigned.
- If you already have a keyword list, it is used with its source and date. If
  not, the Skill can use DataForSEO when authorized; AI-generated keywords are
  labeled unverified and never presented as measured volume.
- A recent-article style ledger records the last five to ten posts so a new
  article does not repeat the same opening, early H2 sequence, proof type and
  CTA. Each article also needs one signature detail that cannot be reused by a
  product-name swap.
- Article length and image count are recommended per article with a rationale.
  There is no universal word count or "one image every N words" rule.

See [cluster and keywords](skills/independent-site-article/references/cluster-and-keywords.md)
and [SEO/GEO delivery](skills/independent-site-article/references/seo-geo-delivery.md),
or read the [recent-article style ledger](docs/article-style-ledger.md).

## Cluster planning

Use [`cluster-architecture`](skills/cluster-architecture/SKILL.md) before writing
when the question is which pages a site needs, how they relate, or what to write
next. It inventories URLs, assigns pillar and cluster roles, checks
cannibalization, finds gaps, prioritizes pages and produces an internal-link
plan. It hands one selected page to `independent-site-article` instead of writing
the manuscript itself. It records URL normalization, excluded patterns,
canonical/redirect/noindex state, orphan pages and controlled status values.

See the [synthetic cluster example](examples/cluster-architecture-small-site/README.md)
for a complete inventory, cluster map, link plan and report.

## Who it is for

- WordPress site owners and editors who publish buying guides or educational content.
- SEO / GEO operators who need a repeatable research, outline and review process.
- People who need a clear article framework for search results and AI-assisted answers, not just a keyword list.
- People who need to place an article within an existing topic structure and verify its internal-link targets.
- People who need a keyword plan with intent and search-volume provenance, not AI-guessed numbers.
- B2B teams preparing quote-request, product-education or comparison pages.
- B2C teams preparing article-led product content.
- Teams with incomplete product knowledge that need missing specifications, evidence and buyer questions surfaced before drafting.
- Writers and editors revising AI-assisted drafts that feel generic, repetitive or over-polished.

It does not replace product, legal or engineering review. It does not invent
missing product facts, guarantee rankings or AI citations, or guarantee a
particular AI-detector result.

Site-wide topic-cluster strategy is available through the standalone
`cluster-architecture` module. The article workflow focuses on the role
and internal links of an individual article.

## Quickstart

Install the complete Skill folder in a compatible agent host before use.
Copy the relevant prompt below and fill in your project information.

The `$skill-name` syntax is intended for hosts that support explicit Skill
invocation. On other compatible hosts, use the Skill name directly.

### 1. Article Writing & Optimization

**Skill:** `independent-site-article`

**Version:** `1.8.0`

**Use when:** Creating a new article or optimizing an existing WordPress article.

### Interactive new-article production

New articles use a staged editorial workflow by default:

1. Research the topic and present meaningful title options,
   each with its intended audience, reader task, search intent,
   editorial angle and candidate keyword.
2. Wait for the user to select a title.
3. Deliver the selected article outline as a copy-ready
   H1/H2/H3 tree with a provisional image plan.
4. Wait for outline approval.
5. Draft, verify, edit and independently review the article.
6. Deliver the manuscript and applicable SEO/GEO,
   source, keyword and visual asset records.

A fixed title can skip title selection. An explicitly
requested one-shot assignment can bypass the interactive
pauses without waiving research or review requirements.

Targeted revisions, title-only work, outline-only work
and reviews retain their requested scope.

See [editorial stage gates](skills/independent-site-article/references/editorial-stage-gates.md).

### Article visual asset delivery

Required new visuals include direct human-readable
asset instructions and individually copyable Markdown
generation prompts or suitable production briefs.

The image package includes relevant composition,
camera and perspective guidance, visual constraints,
aspect ratios, recommended pixel dimensions, filenames,
contextual ALT and actual asset status.

See [Article visual asset delivery](skills/independent-site-article/references/visual-asset-delivery.md).

```text
Use $independent-site-article to create or optimize a WordPress article.

Brand:
Target website:
Article topic or existing URL:
Target market:
Target audience and decision authority:
Business model: B2B / B2C
Content type:
Primary keyword:
Supporting keywords:
Existing cluster and relevant URLs:
Keyword data source:
Competitor references:
Product information and evidence:
Available image assets:
Content goal:
Content language: US English
Analysis and review language: English

Research the topic and existing website before drafting.
Identify search intent, audience needs, topic clusters,
keyword ownership, content gaps and internal-link opportunities.

Deliver an evidence-based article, SEO and GEO delivery sheet,
cluster map, keyword plan, image plan, WordPress publishing fields,
source and claim records, and final quality review.

Determine article length and image count based on search intent
and available evidence. Explain the recommendations.

Apply the required Humanizer for the selected language,
followed by an independent final quality review.

Avoid keyword cannibalization, repetitive content, unsupported
claims, fabricated sources and unverified search metrics.

Do not upload or publish without explicit authorization.
```

Read the [Article Skill](skills/independent-site-article/SKILL.md)
or explore the
[complete article example](examples/project-management-tool-article/README.md).

### 2. Topic Cluster & Site Architecture

**Skill:** `cluster-architecture`

**Version:** `0.5.0 preview`

**Use when:** Planning site architecture, topic clusters, content priorities,
internal links or optimizing existing category pages.

```text
Use $cluster-architecture to audit and optimize my website's
content architecture.

Brand:
Target website:
Sitemap URL or URL inventory:
Target markets:
Target languages:
Business model: B2B / B2C
Priority products or services:
Existing keyword data:
Available analytics and search data:
URL normalization policy:
Excluded URL patterns:
Known redirects and noindex pages:
Analysis and review language: English

Audit the existing website, identify canonical and indexable
URLs, evaluate page roles and map pages into topic clusters.

Analyze keyword ownership, search intent, cannibalization,
content gaps, duplicate content, orphan pages and internal links.

Deliver a site inventory, cluster map, pillar and supporting
page structure, keyword ownership plan, internal-link plan,
prioritized content roadmap and architecture review.

Provide evidence-based recommendations for pages to create,
optimize, merge, redirect or retire.

Distinguish verified findings from proposed architecture
and unverified keyword hypotheses.

Hand off the next prioritized article to
$independent-site-article when appropriate.

Do not invent URLs, search metrics, rankings or traffic data.
Do not write the article manuscript or modify the live website.
```

### Existing category-page optimization

Inspect actual categories and related pages.

Deliver applicable category SEO fields, heading trees,
keyword placement, customer questions, requested copy,
navigation, experience and conversion recommendations.

Preserve actual taxonomy and URL value.

See [category optimization rules](skills/cluster-architecture/references/existing-page-optimization.md).

Read the [Cluster Architecture Skill](skills/cluster-architecture/SKILL.md)
or explore the
[synthetic cluster example](examples/cluster-architecture-small-site/README.md).

### 3. Product Page Creation & Optimization

**Skill:** `independent-site-product-page`

**Version:** `0.8.0 preview`

**Workflow:** `V3.3 Universal`

**Use when:** Creating or optimizing industrial product pages using actual
product images, specifications and engineering evidence.

```text
Use $independent-site-product-page to execute
Product Page Workflow V3.3.

Brand:
Target website:
Product name or existing product URL:
Page type (if known):
Target market and buyer role:
Business model: B2B / B2C / mixed
Execution mode: Standard
Content language: US industrial English
Analysis and review language: English

Use my product images, technical documentation and verified site context.
Identify the product and page type, validate specifications and units,
audit relevant pages, and determine keyword intent and ownership.
Use applicable current official SEO and AI search policies and the
Skill's eight industry benchmark websites as separate reference sources.

Deliver seven product modules: Product Title, Short Description,
Product Features, Technical Specifications, Applications,
Product Detail Images, and Frequently Asked Questions.

Provide copy-ready Rank Math fields, keyword placement, verified internal
links, appropriate structured data recommendations, buyer-fit and inquiry
or purchase guidance, and individual filenames and ALT for supplied images.
Preserve existing URLs and media URLs unless a migration is justified.

Use the required language editor for the publication language and a real
independent final reviewer when available. Report unavailable capabilities,
policy freshness, missing evidence and review limitations. Preserve
technical facts and qualifications; avoid keyword cannibalization,
near-duplicate pages, fabricated specifications and search metrics.

Use matching private project records only with authorization; propose
ledger updates if persistent storage is unavailable. Do not upload,
publish, or modify live settings without explicit authorization.
```

The product workflow supports three execution modes:

| Mode | Recommended use |
| --- | --- |
| Fast | Familiar equipment with current verified project records and sufficient evidence. |
| Standard | Default targeted product audit, keyword decisions, content, SEO and review. |
| Deep | New lines, ambiguous intent, complex equipment or high-priority commercial pages. |

All modes retain evidence, language and independent review requirements.
Brand and target website are supplied at runtime; benchmark sites are
research references, not project identities or technical evidence.
Official policies are checked as relevant, and private project records stay
outside the distributed Skill.

### Product visual asset delivery

Retain all supplied-image SEO records in their original order.

Use an original-asset-first strategy by default.

Prioritize suitable supplied photographs and
verified technical material.

Recommend additional real assets only for material
visual gaps.

Do not automatically provide AI image prompts during
routine product-page production.

When generation or editing prompts are explicitly
requested or authorized, deliver direct asset
instructions and separate copy-ready Markdown
prompts or appropriate real-production briefs.

Preserve actual equipment geometry and documented
components. Do not present synthetic imagery as
authentic product, factory or customer evidence.

Existing suitable photographs do not require
regeneration.

Keep all visual planning records within the existing
image SEO delivery block.

See [Product visual asset delivery](skills/independent-site-product-page/references/visual-asset-delivery.md).

Read the [Product Page Skill](skills/independent-site-product-page/SKILL.md)
and the [official policy registry](skills/independent-site-product-page/assets/policy-source-registry.csv).
For optional offline checks and end-to-end test instructions, see
[product tests](skills/independent-site-product-page/tests/README.md).
The offline checks do not prove actual agent behavior or editorial approval.

### Shared requirements

- Replace blank fields with your own project information.
- Choose the publication and analysis languages independently.
- Install the complete Skill folder and required dependencies.
- Use current, verified sources and user-authorized keyword data.
- Report unavailable tools, missing evidence and review limitations.
- Never describe self-review as independent final review.
- Keep private project data outside the public Skill repository.
- Obtain separate authorization before uploading or publishing.

No specific model, paid research provider or CMS connection is required.
Missing capabilities limit what can be verified.

## See a full example

The [project management tool example](examples/project-management-tool-article/README.md)
shows the complete handoff:

| Stage | File |
| --- | --- |
| Brief | [brief.md](examples/project-management-tool-article/brief.md) |
| Evidence ledger | [sources.csv](examples/project-management-tool-article/sources.csv) |
| Claim checks | [claims.csv](examples/project-management-tool-article/claims.csv) |
| First draft | [draft-v1.md](examples/project-management-tool-article/draft-v1.md) |
| Review decision | [review.md](examples/project-management-tool-article/review.md) |
| Final article | [final.md](examples/project-management-tool-article/final.md) |
| Final review record | [final-review.md](examples/project-management-tool-article/final-review.md) |
| WordPress fields | [wordpress-fields.md](examples/project-management-tool-article/wordpress-fields.md) |
| Cluster map | [cluster-map.csv](examples/project-management-tool-article/cluster-map.csv) |
| Keyword plan | [keyword-plan.csv](examples/project-management-tool-article/keyword-plan.csv) |
| Image plan | [image-plan.csv](examples/project-management-tool-article/image-plan.csv) |
| SEO/GEO sheet | [seo-geo-delivery.md](examples/project-management-tool-article/seo-geo-delivery.md) |

The example is synthetic and clearly labeled. Do not publish its fictional brand,
placeholders or product details as real claims.

## See a training-manual opening rewritten

The [audience rewrite example](examples/audience-rewrite/README.md) shows the same
generic topic as a textbook-style introduction and as a decision-led opening for
an operations lead. It includes the review findings that explain what changed.

## What the output looks like

<p align="center">
  <img src="docs/assets/delivery-preview.png" alt="Rendered preview of a cluster map, keyword plan and SEO/GEO delivery sheet" width="1100">
</p>

The preview uses the synthetic project-management example. Open the
[SEO/GEO sheet](examples/project-management-tool-article/seo-geo-delivery.md),
[keyword plan](examples/project-management-tool-article/keyword-plan.csv) or
[image plan](examples/project-management-tool-article/image-plan.csv) for the
underlying files.

## Workflow catalog

| Workflow | Status | Installable Skill | Scope |
| :--- | :--- | :--- | :--- |
| **Articles** | **Available · v1.8.0** | [`independent-site-article`](skills/independent-site-article/SKILL.md) | Type-aware articles with audience calibration, cluster and keyword planning, cannibalization checks, SEO / GEO delivery, image planning, evidence checks, language editing, and final review. |
| **Cluster architecture** | **Available · v0.5.0 preview** | [`cluster-architecture`](skills/cluster-architecture/SKILL.md) | Site inventory, topic clusters, pillar roles, cannibalization, content gaps, priorities and internal-link plans. |
| **Product pages** | **Available · v0.8.0 preview** | [`independent-site-product-page`](skills/independent-site-product-page/SKILL.md) | Industrial product research, evidence-driven naming, benchmark application, editorial originality, product-specific information gain, SEO and AI search, keyword ownership, CRO, image SEO and independent review. |
| **Case studies** | Planned | Not released | Customer permission, project evidence, measured outcomes, narrative, and attribution review. |
| **UI/UX improvements** | Planned | Not released | Existing-site audit, page structure, design handoff, responsive behavior, and implementation QA. |

Only **Available** modules can be installed. Planned modules are specifications,
not placeholder Skills. See the [roadmap](docs/roadmap.md) and machine-readable
[catalog](catalog.json).

## Installation

Use your agent host's documented Skill installation method. The source repository is:

```text
https://github.com/METAXGTSEOSEM/wordpress-content-skills
```

1. Download the release ZIP or use a host-supported repository installer.
2. Select the Skill folders required for your project:
   - `skills/independent-site-article/` for article production.
   - `skills/cluster-architecture/` for site-level cluster planning.
   - `skills/independent-site-product-page/` for product page creation and optimization.
   Preview modules are available on `main` and may not be included in the latest tagged release.
3. Keep the complete folder, including `SKILL.md`, `references/`, `assets/` and
   `agents/`. Copying only `SKILL.md` leaves required instructions and templates behind.
4. For article and product content production, install the applicable language editor listed below
   and make the Skills available to the coordinating assistant.
5. Confirm the host can load the Skill and its supporting files before starting
   an article, product page or architecture audit.

For discovery and installation, use only entries marked `available` in
[catalog.json](catalog.json). Planned modules have no installation path.
Installing the article module does not register a fixed set of global subagents.
The cluster module is a planning Skill; it does not crawl or publish by itself.

### Language editing dependencies

| Output language | Required Skill | Source |
| :--- | :--- | :--- |
| English, the default | `humanizer` | [blader/humanizer](https://github.com/blader/humanizer) |
| Chinese, only when explicitly requested | `humanizer-zh` | [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) |

All repository documentation, templates, Skill instructions, and interface
metadata are in English. An explicit article-language request may override the
English output default.

The required editor must actually be available and used. Missing dependencies
are reported; ordinary rewriting is never labeled as a completed Humanizer pass.
Third-party Skill text is not bundled.

## How an article moves through review

```mermaid
flowchart LR
    P[Audience + cluster + keywords] --> A[Brief and research]
    A --> B[Draft]
    B --> C[Fact check]
    B --> D[SEO and AI-search review]
    C --> E[Revision]
    D --> E
    E --> F[Humanizer]
    F --> G[Independent final review]
    G -->|Rework| E
    G -->|Pass| H[Delivery]
    H --> I[Authorized CMS QA]
```

| Role | Responsibility |
| :--- | :--- |
| Cluster and keyword planner | Cluster map, cannibalization check, focus and secondary keywords, and internal-link plan. |
| Researcher | Search intent, first-party material, source records, and outline. |
| Writer | Evidence-based drafting and revisions. |
| Fact checker | Claims, figures, specifications, scope, and citations. |
| Search reviewer | Reader intent, SEO, AI-search considerations, and technical unknowns. |
| Language editor | The specified Humanizer, with meaning and sources preserved. |
| Final reviewer | Independent assessment of the exact edited version. |
| Publishing reviewer | CMS and page checks within the authorized scope. |

The coordinator can pass these roles to available general-purpose subagents. A
host without delegation can produce a draft and self-review report, but must mark
independent review as pending.

## WordPress handoff

- [WordPress publishing fields](docs/wordpress-fields.md): H1, SEO title, meta
  description, slug, excerpt, taxonomy, media, schema and B2B/B2C CTA differences.
- [Publishing checklist](docs/publishing-checklist.md): what to verify before,
  during and after publishing.
- [Example field pack](examples/project-management-tool-article/wordpress-fields.md):
  a concrete handoff an editor can review.

The Skill does not write to WordPress by default. A CMS connection, publishing
action or production change requires separate authorization.

## Compatibility and data

- [Compatibility and requirements](docs/compatibility.md): tested and untested
  hosts, optional research, subagent support and review limitations.
- [Data handling and permissions](docs/data-handling.md): what the Skill reads,
  what it writes, and what it does not do by default.
- [FAQ](docs/faq.md): plugin vs Skill, publishing, API keys, languages, SEO
  plugins, missing data and updates.

## Quality boundaries

<details>
<summary><strong>Quality boundaries and required checks</strong></summary>

- Verify current primary sources; the policy baseline is not permanently current.
- Do not invent specifications, testimonials, experience, certifications, statistics, or search data.
- Recheck facts and qualifiers after language editing.
- Do not substitute word-count targets, keyword density, NLP scores, or AI-detector scores for review.
- Keep search-crawler access distinct from model-training permission.
- Require separate authorization for CMS writes, publishing, and production changes.
- Do not promise rankings, indexing, AI citations, or AI-detector results.

</details>

## Project layout

```text
catalog.json                     Available and planned modules
skills/
  independent-site-article/      The installable article workflow
    SKILL.md
    agents/openai.yaml
    references/                  Workflow, content types, audience, cluster/keywords, SEO/GEO and policy sources
    assets/                      Brief, cluster, keyword, image, delivery and style-ledger templates
  cluster-architecture/           Site inventory, clusters, gaps, priorities and link plans
    SKILL.md
    agents/openai.yaml
    references/                   Architecture method
    assets/                       Brief, inventory, cluster map, link plan and report templates
  independent-site-product-page/  Universal product page workflow V3.3
    SKILL.md
    agents/openai.yaml
    references/                   Product naming, descriptions, FAQ, project setup and review
    assets/                       Product evidence, keyword ownership, image SEO and delivery
    tests/                        Behavior test scenarios
examples/
  project-management-tool-article/  Complete synthetic article package
  audience-rewrite/                  Training-manual vs decision-led opening
  cluster-architecture-small-site/   Synthetic site inventory, cluster and link example
docs/
  architecture.md                Packaging and compatibility rules
  compatibility.md               Host requirements and limits
  data-handling.md               Reads, writes and permissions
  faq.md                         Common questions
  quality-gates.md               PASS / REWORK / BLOCKED acceptance criteria
  article-style-ledger.md        Rolling recent-article differentiation guide
  publishing-checklist.md        WordPress pre/post-publish checks
  roadmap.md                     Planned workflow specifications
  wordpress-fields.md            Field mapping and handoff guidance
SECURITY.md                      Private vulnerability reporting
CODE_OF_CONDUCT.md               Community behavior and reporting
scripts/
  validate.py                    Catalog, packaging, language, and link checks
```

To add a workflow, follow [CONTRIBUTING.md](CONTRIBUTING.md). Each installable
module must remain self-contained because a host may copy its folder without the
rest of this repository.

Run the library checks with Python 3.9 or later:

```bash
python3 scripts/validate.py
```

## Community and feedback

- Use the [Bug report](.github/ISSUE_TEMPLATE/bug_report.yml) or
  [Feature request](.github/ISSUE_TEMPLATE/feature_request.yml) template.
- Ask usage questions in [Discussions Q&A](https://github.com/METAXGTSEOSEM/wordpress-content-skills/discussions/categories/q-a).
- Share a redacted output in [Show and tell](https://github.com/METAXGTSEOSEM/wordpress-content-skills/discussions/categories/show-and-tell).
- Read [quality gates](docs/quality-gates.md), [security policy](SECURITY.md) and [code of conduct](CODE_OF_CONDUCT.md).

Remove credentials, customer names, private messages and unpublished product
data before posting. An Issue or Discussion is not authorization to publish a
page or change a live site.

## Updates and attribution

Check [CHANGELOG.md](CHANGELOG.md) before updating installed Skills. Preserve
existing Skill identifiers; add new modules rather than expanding the article
workflow into unrelated tasks.

The editorial process draws on evidence-based review and revision practices.
Search guidance is checked against primary documentation, and language editing
uses the specified external projects. See [THIRD_PARTY.md](THIRD_PARTY.md) for
sources and [LICENSE](LICENSE) for the license covering this repository.


## Global Benchmark Library


**Benchmark Intelligence v1.2.0**

[Objective-driven research](shared/benchmarks/objective-driven-routing.md)
supports domain research, cross-industry methods, open discovery
and evidence-aware adaptation.

The registered websites are a starting resource pool, not a limit
on research.

**[Browse benchmark websites by business model](shared/benchmarks/BENCHMARK-WEBSITES.md)**

The [shared benchmark library](shared/benchmarks/README.md) provides
business-adaptive research for all available and future content Skills.

The initial registry includes 91 distinct supplied URL entries:
20 standard-product, 25 custom-product, 40 consumer ecommerce and
eight specialist industrial memberships, with two overlapping entries.

All existing specialist reference websites remain unchanged.

Select relevant references according to the current business model,
industry, page type, research objective and verified evidence.

The central library is synchronized into standalone Skill packages:

```bash
python3 scripts/sync_benchmarks.py --write
python3 scripts/sync_benchmarks.py --check
```

Candidate registration is not a verified website audit or proof of
search ranking, traffic, conversion or AI citation performance.

## Existing-page optimization intelligence

The three available Skills support existing-page
improvement within their respective responsibilities.

- Article: existing articles and reader decisions.
- Product: industrial product pages and buyer decisions.
- Cluster: architecture and existing category optimization.

Substantive work starts with actual page inspection.

Deliver applicable current-versus-proposed SEO fields,
headings, keyword placement, customer-question coverage,
content improvements, page experience, conversion
recommendations and implementation guidance.

Use relevant methods from the existing benchmark library.

Distinguish actual observations, measured findings,
proposed changes and verified implementation.

Preserve existing Article approval stages, Product
original-asset-first rules and publishing authorization.

Standalone references:

- [Article optimization](skills/independent-site-article/references/existing-page-optimization.md)
- [Product optimization](skills/independent-site-product-page/references/existing-page-optimization.md)
- [Cluster and category optimization](skills/cluster-architecture/references/existing-page-optimization.md)

No independent UI/UX implementation module is added.
