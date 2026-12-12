<h1 align="center">WordPress Content Skills</h1>

<p align="center">
  <strong>Research. Create. Optimize. Review.</strong><br>
  Evidence-based content production, website architecture,
  SEO / GEO and existing-page optimization for independent websites.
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
  <strong>Article · Product · Cluster</strong><br>
  Three installable Skills for content, search visibility,
  customer decision support and page improvement.
</p>

<p align="center">
  <a href="#workflow-catalog">Workflows</a> ·
  <a href="#installation">Install</a> ·
  <a href="#quickstart">Quickstart</a> ·
  <a href="#skill-workflows">Skill workflows</a> ·
  <a href="#existing-page-optimization">Page optimization</a> ·
  <a href="#global-benchmark-library">Benchmarks</a> ·
  <a href="#examples--output-preview">Examples</a> ·
  <a href="docs/compatibility.md">Compatibility</a> ·
  <a href="docs/faq.md">FAQ</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

<p align="center">
  <img src="docs/assets/cover.svg" alt="WordPress Content Skills project cover" width="1200">
</p>

---

## Project Overview

WordPress Content Skills is a modular collection of agent
instructions for research, content production, website
architecture and existing-page improvement.

It supports evidence-based articles, industrial product
pages, category-page optimization, topic clusters,
keyword ownership, SEO / GEO / AEO, customer decision
support and scoped page-experience and conversion review.

The workflows are designed for WordPress publishing
and can be used for planning and content delivery in
other suitable independent-site contexts.

This project is an agent Skill library, not a WordPress
plugin, automatic website crawler or autonomous
publishing service.

**Current release:** `1.5.0` · **Available modules:** `3` · **License:** MIT

The latest tagged release remains `v1.5.0`.
The Skill versions below describe the current
`main` branch and may be newer than that release.

**Repository:** [METAXGTSEOSEM/wordpress-content-skills](https://github.com/METAXGTSEOSEM/wordpress-content-skills)

### Core capabilities

- Research and evidence-based content production.
- Existing article, industrial product and category-page optimization.
- Topic clusters, keyword ownership and internal-link planning.
- SEO titles, metadata, headings and actionable keyword placement.
- Customer-question coverage, buyer decision support and information gain.
- Evidence-based UI/UX and CRO recommendations.
- Image SEO, visual planning and conditional asset prompts.
- Independent review, quality gates and implementation guidance.
- Objective-driven research using a shared 91-website benchmark library.

The applicable capabilities depend on the selected Skill,
page type, requested scope, evidence and host tools.

### Who it is for

- WordPress website owners, editors and developers.
- SEO, GEO and international growth teams.
- B2B manufacturers and custom engineering businesses.
- B2C teams planning website content and customer education.
- Industrial product teams preparing technical and commercial content.
- Operators improving already published pages and website architecture.

The Product Skill remains an industrial product-page
workflow, including suitable industrial B2C and mixed
commercial contexts. It is not a universal consumer
ecommerce product-copy generator.

## Workflow Catalog

| Workflow | Current main version | Installable Skill | Primary use |
| --- | --- | --- | --- |
| Article | v1.8.1 | [`independent-site-article`](skills/independent-site-article/SKILL.md) | New articles, existing-article optimization and editorial review |
| Product | v0.8.2 preview | [`independent-site-product-page`](skills/independent-site-product-page/SKILL.md) | Industrial product creation, optimization and buyer decision support |
| Cluster | v0.5.1 preview | [`cluster-architecture`](skills/cluster-architecture/SKILL.md) | Site architecture, topic clusters and category-page optimization |

Product uses Workflow V3.3.

### Capability matrix

| Task | Article | Product | Cluster |
| --- | :---: | :---: | :---: |
| Create a new article | Primary | — | Planning |
| Optimize an existing article | Primary | — | Planning |
| Create an industrial product page | — | Primary | Planning |
| Optimize an industrial product page | — | Primary | Planning |
| Optimize a category page | — | — | Primary |
| Site-wide topic architecture | Page role | Page role | Primary |
| Heading and keyword placement | Yes | Yes | Yes |
| Keyword cannibalization review | Yes | Yes | Yes |
| Customer problem-solving review | Yes | Yes | Yes |
| Scoped page-experience review | Yes | Yes | Yes |
| Decision-path and CRO recommendations | Yes | Yes | Yes |
| Benchmark research | Yes | Yes | Yes |
| Before-and-after recommendations | Yes | Yes | Yes |

Only entries marked `available` in the
[machine-readable catalog](catalog.json) are installable.

Independent case-study production and full UI/UX
implementation remain planned. Existing-page experience
review does not imply that a separate redesign or
implementation Skill is installed.

## Installation

### Install the latest Skills

Use the documented installation method supported
by your agent host.

To obtain the current main-branch versions:

```bash
git clone https://github.com/METAXGTSEOSEM/wordpress-content-skills.git
```

Alternatively, download the
[main branch ZIP](https://github.com/METAXGTSEOSEM/wordpress-content-skills/archive/refs/heads/main.zip).

Install the complete folders you need:

```text
skills/independent-site-article/
skills/independent-site-product-page/
skills/cluster-architecture/
```

Keep each folder intact, including `SKILL.md`,
`references/`, `assets/`, `agents/` and its other
supporting files.

Copying only `SKILL.md` leaves required instructions
and templates behind.

Confirm that the host can discover the installed Skill,
read its supporting files and invoke the selected workflow.

See [compatibility and requirements](docs/compatibility.md)
for host-specific requirements and known limitations.

### Tagged releases

The [releases page](https://github.com/METAXGTSEOSEM/wordpress-content-skills/releases)
provides versioned repository snapshots.

A tagged release may not contain the current main-branch
Skill versions or preview modules.

Use `main` when you specifically need the latest
documented Skill capabilities.

### Language editing dependencies

| Publication language | Required editing method | Source |
| --- | --- | --- |
| English | `humanizer` | [blader/humanizer](https://github.com/blader/humanizer) |
| Chinese | `humanizer-zh` | [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) |
| Other requested languages | Appropriate competent language-specific editing | Record the actual authorized method |

Install the applicable required editor for Article
and Product content production.

The editor must actually be available and used.
Ordinary rewriting is not a completed Humanizer pass.

Third-party Skill text is not bundled.

Repository documentation, templates, Skill instructions
and interface metadata are written in English.

Article defaults to English unless another language
is explicitly requested. Product defaults to US
industrial English for publication and the user's
language for analysis. Explicit supported language
preferences take precedence.

### Updating an existing installation

For a clean local repository clone, update main:

```bash
git switch main
git pull --ff-only origin main
```

Then refresh the installed Skill folders using
the host's documented update method.

Updating a repository clone does not necessarily
update independent copies already installed in
an agent host.

Check [CHANGELOG.md](CHANGELOG.md) before updating.

## Quickstart

Install and load the corresponding Skill before use.

The `$skill-name` syntax is for hosts that support
explicit Skill invocation. In other compatible hosts,
use the Skill name directly.

The following short prompts are starting points.
The loaded Skill supplies the detailed workflow.

### 1. Create a new article

```text
Use $independent-site-article to create an article.

Website:
Topic:
Target market:
Target audience:
Publication language:

Research the topic and existing website.
Present meaningful title options and wait for my selection.
Then deliver a heading-tree outline and wait for approval
before drafting the article.
```

### 2. Optimize an existing article

```text
Use $independent-site-article to optimize this published article.

Article URL:

Inspect the actual article and relevant existing pages.
Review reader questions, search intent, heading structure,
keyword placement, content quality, source freshness,
reading experience, internal links and next-step guidance.

Preserve useful content and the existing URL by default.

Provide current-versus-proposed fields, exact replacement
content, implementation locations and verification steps.
Do not publish without authorization.
```

### 3. Create an industrial product page

```text
Use $independent-site-product-page to create a product page.

Website:
Product name:
Product images:
Technical specifications:
Target market:
Buyer role:

Follow Product Page Workflow V3.3.
Research suitable references and use verified product evidence.
Deliver the seven product content modules, SEO fields,
internal links, complete adaptive image filenames and ALT,
and the applicable final review.

Prioritize original product assets.
Do not automatically generate image prompts.
```

### 4. Optimize an existing product page

```text
Use $independent-site-product-page to optimize this published page.

Product URL:

Inspect the actual page and relevant category and sibling pages.

Evaluate existing headings, SEO fields, keyword placement,
buyer engineering questions, technical information,
page experience, trust evidence and conversion routes.

Preserve actual product facts, useful content,
existing URLs and suitable original assets.

Provide concrete before-and-after recommendations,
copy-ready replacements, implementation locations
and verification requirements.
Do not modify the live website without authorization.
```

### 5. Optimize an existing category page

```text
Use $cluster-architecture to optimize this category page.

Category URL:

Inspect the actual category, related products,
parent categories and competing pages.

Review category intent, keyword ownership,
heading hierarchy, product discovery, customer questions,
page layout and conversion paths.

Deliver proposed SEO title, H1, meta description,
Rank Math focus keywords, supporting terms,
current and proposed heading trees,
keyword placement and appropriate category copy.

Include relevant listing-placement recommendations,
verified internal links, before-and-after changes,
implementation priorities and verification steps.

Preserve existing URLs and actual taxonomy.
Do not modify the live website without authorization.
```

### 6. Plan website architecture

```text
Use $cluster-architecture to audit my website.

Website:
Sitemap:
Target market:
Priority products or services:

Analyze existing URLs, page roles, topic clusters,
keyword ownership, cannibalization, content gaps,
navigation and internal links.

Deliver a prioritized improvement roadmap and
route supported production assignments to the
appropriate Article or Product Skill.
```

### Choose an optimization scope

| Mode | Intended result |
| --- | --- |
| Audit only | Evidence-based findings and prioritized recommendations |
| Targeted revision | Changes to specified headings, SEO fields, copy or other elements |
| Substantive optimization | Scoped content, search, experience and decision-path review |
| Implementation | Separately authorized changes using suitable available tools |
| Post-change verification | Actual inspection and measured observations where available |

A page URL and a clear request are often enough to begin.
Supply additional facts or access when they materially
affect the task.

## Outline and publishing format

Applicable outlines and heading-tree comparisons
use Unicode Tree Diagrams in fenced text blocks.

```text
📂 H1: Article Title
┃
┣━ 01 H2: Selection Requirements
┃  ┣━ H3: Capacity
┃  ┗━ H3: Dimensions
┃
┗━ 02 H2: Installation Options
   ┣━ H3: Floor-Mounted Installation
   ┗━ H3: Pit-Mounted Installation
```

Tree notation, planning numbers and literal heading
labels are for editorial review only.

Publishable content retains normal semantic headings
without planning markers or editorial annotations.

See the standalone standards for
[Article](skills/independent-site-article/references/unicode-tree-output.md),
[Product](skills/independent-site-product-page/references/unicode-tree-output.md)
and [Cluster](skills/cluster-architecture/references/unicode-tree-output.md).

## Skill Workflows

### Article — creation and optimization

<details>
<summary><strong>View Article workflow, content types and deliverables</strong></summary>

[`independent-site-article`](skills/independent-site-article/SKILL.md)
is an evidence-based editorial workflow for articles,
buying guides, educational content, comparisons,
technical explanations and existing-article revisions.

#### Interactive new-article production

```mermaid
flowchart TD
    A[Research and audience analysis] --> B[Title options]
    B --> C[User selects title]
    C --> D[Heading-tree outline and provisional image plan]
    D --> E[User approves outline]
    E --> F[Draft]
    F --> G[Fact check]
    F --> H[SEO and AI-search review]
    G --> I[Revision]
    H --> I
    I --> J[Language editing]
    J --> K[Independent final review]
    K -->|Rework| I
    K -->|Pass| L[Delivery]
    L --> M[Authorized CMS QA]
```

The default title stage presents meaningful alternatives
with reader roles, decision authority, search intent,
editorial angles and keyword candidates.

The outline is delivered as a hierarchical heading tree
with provisional visual placements.

An explicitly fixed title may skip title selection.
An explicitly requested one-shot assignment can bypass
interactive pauses without waiving research or review.

Existing-article revisions, targeted corrections,
title-only requests, outline-only requests and reviews
retain their authorized scope.

See [editorial stage gates](skills/independent-site-article/references/editorial-stage-gates.md).

#### Article types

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

The selected type defines reader needs, evidence
priorities, editorial coverage and review gates.

It does not impose a universal heading sequence,
word count or keyword-density target.

See [content types](skills/independent-site-article/references/content-types.md).

#### Audience, keywords and originality

Article research identifies the reader's decision role,
page intent, cluster membership, keyword ownership,
relevant entities, information gaps and internal links.

Use authorized keyword data with source and date.
DataForSEO or another suitable provider may be used
when authorized.

Unverified keyword hypotheses are not measured volume,
difficulty or ranking data.

Recent-article comparison and the optional private
style ledger help avoid repetitive openings, structural
patterns, evidence types and CTA formulas.

Recommend length and image count according to the
actual reader task and available evidence.

Set the provisional length range before drafting.
Record the actual length and explain material variance.
Measure English articles in words and Chinese articles
in characters.

Where suitable evidence is available, compare recent
articles using the existing style-ledger guidance
and identify a meaningful original contribution.

See [cluster and keywords](skills/independent-site-article/references/cluster-and-keywords.md),
[SEO/GEO delivery](skills/independent-site-article/references/seo-geo-delivery.md)
and the [article style ledger](docs/article-style-ledger.md).

#### Article image delivery

For applicable new visuals, provide direct asset
instructions and individual copy-ready Markdown
generation prompts or suitable real-production briefs.

Include relevant camera, composition and perspective
guidance, visual constraints, aspect ratio, pixel
dimensions, recommended filename, contextual ALT
and actual asset status.

Record image purpose, placement, caption,
source and rights status.

Keep visual prompts outside publishable prose.

Preserve useful existing images during revisions.

See [Article visual asset delivery](skills/independent-site-article/references/visual-asset-delivery.md).

#### Article deliverables

- Manuscript or requested revision.
- Cluster map and keyword plan.
- SEO/GEO delivery sheet and WordPress fields.
- Source and claim records.
- Image plan and applicable visual instructions.
- Internal-link recommendations.
- Factual, language and independent review status.
- Existing-page findings and implementation guidance when applicable.

See [existing-article optimization](skills/independent-site-article/references/existing-page-optimization.md).

</details>

### Product — creation and optimization

<details>
<summary><strong>View Product Workflow V3.3, modules and delivery rules</strong></summary>

[`independent-site-product-page`](skills/independent-site-product-page/SKILL.md)
uses Product Page Workflow V3.3 for evidence-based
industrial product content.

It adapts to standard equipment, configurable and
custom products, actual built machines, product families,
meaningful variants and relevant buying routes.

```mermaid
flowchart TD
    A[Product evidence and classification] --> B[Site and benchmark research]
    B --> C[Keyword ownership and naming]
    C --> D[Buyer decision and content planning]
    D --> E[Seven product modules]
    E --> F[SEO fields and conversion guidance]
    F --> G[Adaptive image coverage and SEO]
    G --> H[Language and independent review]
    H --> I[Delivery]
```

#### Seven product content modules

| Module | Purpose |
| --- | --- |
| Product Title | Accurate product identity and naming |
| Short Description | Product-specific value and buyer context |
| Product Features | Verified characteristics and technical benefits |
| Technical Specifications | Evidence-supported technical parameters |
| Applications | Relevant verified or properly qualified use contexts |
| Product Detail Images | Applicable detail titles and descriptions |
| Frequently Asked Questions | Relevant buyer questions and supported answers |

#### Five delivery blocks

| Block | Output |
| --- | --- |
| 1 | Analysis and audit |
| 2 | WordPress product content |
| 3 | SEO, internal links and conversion guidance |
| 4 | All image SEO and applicable visual planning |
| 5 | Final review and implementation guidance |

#### Execution modes

| Mode | Recommended use |
| --- | --- |
| Fast | Familiar products with suitable verified records and sufficient evidence |
| Standard | Default targeted product research, content and SEO review |
| Deep | Complex equipment, ambiguous intent, new product lines or high-priority commercial pages |

All modes retain applicable factual, language,
evidence and independent-review requirements.

#### Original-asset-first visual strategy

Prioritize suitable supplied product photographs,
technical drawings and verified application imagery.

Retain supplied-image records in their original order.

Provide individual SEO filename recommendations,
contextual ALT and applicable detail titles
and descriptions.

Plan the full intended product gallery from actual
product characteristics and buyer information needs.

Supplied reference images do not limit the recommended
image count. Do not impose fixed counts or ranges.

Deliver filenames and provisional ALT for each additional
planned real asset. Verify the actual image before use.

See [adaptive image coverage](skills/independent-site-product-page/references/adaptive-image-coverage.md).

Do not automatically produce AI generation or
editing prompts during routine product-page work.

When explicitly requested or authorized, apply
the complete visual prompt standard.

Never substitute synthetic imagery for required
authentic product evidence.

Preserve actual equipment geometry, components
and documented technical characteristics.

Keep visual planning within the existing image
SEO delivery block.

See [Product visual asset delivery](skills/independent-site-product-page/references/visual-asset-delivery.md).

#### Product deliverables

- Verified product identification and differentiation.
- Seven content modules and five delivery blocks.
- Copy-ready SEO and Rank Math recommendations.
- Keyword placement and ownership decisions.
- Technical specifications, applications and buyer-fit information.
- Verified internal-link recommendations.
- Appropriate structured-data guidance.
- Per-image filename and ALT recommendations.
- Customer decision, inquiry and purchase-path recommendations.
- Evidence, language and independent review status.

See [existing-product optimization](skills/independent-site-product-page/references/existing-page-optimization.md),
the [official policy registry](skills/independent-site-product-page/assets/policy-source-registry.csv)
and [product tests](skills/independent-site-product-page/tests/README.md).

</details>

### Cluster — architecture and category optimization

<details>
<summary><strong>View architecture and category optimization workflows</strong></summary>

[`cluster-architecture`](skills/cluster-architecture/SKILL.md)
connects website structure, actual business entities,
reader needs, page roles and keyword ownership.

#### Cluster planning

```mermaid
flowchart TD
    A[Website and business intelligence] --> B[URL inventory]
    B --> C[Page roles and topic clusters]
    C --> D[Intent and keyword ownership]
    D --> E[Content gaps and internal links]
    E --> F[Prioritized improvement plan]
    F --> G[Article handoff]
    F --> H[Industrial Product handoff]
    F --> I[Category optimization]
```

Architecture research covers canonical URL policy,
index controls, existing and proposed pages,
navigation hierarchy, multilingual relationships,
orphan findings, contextual-link gaps and competing intents.

Shared terminology does not by itself establish
harmful keyword cannibalization.

Select the least destructive supported action.
Do not automatically merge, canonicalize, noindex
or retire useful independent pages.

#### Category-page optimization

The category workflow supports existing product
or service categories, editorial archives and
other relevant hubs within the defined scope.

Evaluate:

- Actual category membership and taxonomy.
- Search intent and keyword ownership.
- SEO title, H1 and semantic heading hierarchy.
- Meta description and existing URL protection.
- Category introduction and relevant explanatory content.
- Product or service discovery and selection support.
- Listings, filters, sorting and navigation where relevant.
- Pagination and faceted navigation where material.
- Customer questions and decision information.
- Observed page layout and next-step paths.

Provide copy-ready proposed category fields and
requested content revisions, appropriate heading
trees, keyword placement, verified internal links
and implementation recommendations.

Do not force an article-like structure or unnecessary
long copy onto a category page.

Do not invent category membership, product capabilities,
availability, prices or observed interface behavior.

See [category optimization rules](skills/cluster-architecture/references/existing-page-optimization.md).

#### Cluster deliverables

- Site inventory.
- Cluster map and page roles.
- Keyword ownership and cannibalization decisions.
- Content gaps and prioritized page actions.
- Verified or proposed internal-link plan.
- Category optimization records when requested.
- Architecture review and cross-Skill handoffs.

Cluster does not produce full article manuscripts or
industrial product detail copy. Supported assignments
are routed to the corresponding workflow.

Standalone service-page production, case studies
and full UI/UX implementation remain outside the
current production scope.

</details>

## Existing-page Optimization

All three Skills support existing-page improvement
within their respective responsibilities.

Substantive optimization begins with actual target
page inspection or suitable supplied page evidence.

### Optimization workflow

```mermaid
flowchart TD
    A[Existing page evidence] --> B[Reader and customer questions]
    B --> C[Heading and keyword audit]
    C --> D[Content and information gain]
    D --> E[Page experience and decision paths]
    E --> F[Relevant benchmark methods]
    F --> G[Before-and-after recommendations]
    G --> H[Authorized implementation]
    H --> I[Post-change verification]
```

### What the audit considers

| Dimension | Applicable review |
| --- | --- |
| Current page baseline | Actual content, public metadata, headings, relevant links and page identity |
| SEO / GEO / AEO | Intent, keyword ownership, clarity, answer coverage and search considerations |
| Heading structure | Observed H1/H2/H3/H4 hierarchy, shared templates and proposed heading tree |
| Keyword placement | Primary focus keyword, related plugin fields, secondary terms and semantic entities |
| Customer questions | Existing answers, evidence, missing information and decision risks |
| Content quality | Accuracy, freshness, originality and meaningful information gain |
| UI/UX | First screen, module hierarchy, reading experience and responsive layout |
| CRO | Relevant decision path, trust evidence, CTA and observable conversion friction |
| Benchmark research | Actual relevant pages and contextually transferable methods |
| Implementation | Exact replacements, locations, priorities, dependencies and verification |

Apply the relevant dimensions rather than forcing
a fixed checklist onto every minor revision.

### Evidence boundaries

<details>
<summary><strong>View evidence requirements and verification limits</strong></summary>

| Evidence | What it can support |
| --- | --- |
| HTML | Accessible source content, metadata, headings and links |
| Rendered DOM | Actual rendered structure within the inspected scope |
| Desktop screenshot | Observed desktop layout at the recorded viewport |
| Mobile screenshot | Observed mobile layout at the recorded viewport |
| Browser interaction | Actually tested navigation and controls |
| Authorized CMS records | Actual backend fields and settings |
| GSC | Recorded queries and search-performance observations |
| GA4 | Recorded behavior and conversion events |
| Ads search terms | Observed paid-search intent |
| Inquiry or CRM records | Observed customer needs and lead quality |
| Performance measurements | Actual lab or field performance within measured scope |

Public metadata does not reveal all Rank Math settings.
A screenshot does not prove that forms work.
Desktop evidence does not establish mobile behavior.
Heuristic analysis does not establish conversion uplift.

Mark unverified items and evidence limitations clearly.

</details>

### Before-and-after delivery

For material findings, provide an actionable record:

| Field | Expected information |
| --- | --- |
| Location | Actual section, element or verified CMS field |
| Current state | Observed content or issue |
| Evidence | Supporting source and inspection scope |
| Proposed change | Concrete replacement or implementation recommendation |
| Reader benefit | Relevant question or decision improved |
| Priority | Reason, risk, dependencies and effort |
| Verification | Appropriate post-change inspection method |

Protect existing URLs, useful content and genuine assets.

Distinguish page-specific changes from shared Elementor,
theme, navigation and taxonomy changes.

Do not invent backend settings, widget names or
implementation details that were not inspected.

Actual publishing, redesign implementation, form
submission and account changes require separate
authorization and suitable tools.

Read the standalone optimization standards:

- [Article optimization](skills/independent-site-article/references/existing-page-optimization.md)
- [Product optimization](skills/independent-site-product-page/references/existing-page-optimization.md)
- [Cluster and category optimization](skills/cluster-architecture/references/existing-page-optimization.md)

## Global Benchmark Library

**Benchmark Intelligence v1.2.0**

The shared reference library supports business-adaptive,
objective-driven research across all three Skills.

| Reference grouping | Memberships |
| --- | ---: |
| Standard-product B2B | 20 |
| Custom-product B2B | 25 |
| Consumer ecommerce | 40 |
| Specialist industrial | 8 |

The registry contains **91 distinct URL entries**
and 93 group memberships, including two overlaps.

Browse the
[benchmark website directory](shared/benchmarks/BENCHMARK-WEBSITES.md)
or the [CSV registry](shared/benchmarks/benchmark-registry.csv).

### Research tracks

| Track | Purpose |
| --- | --- |
| DOMAIN_RESEARCH | Terminology, industry context, technical accuracy and applications |
| METHOD_RESEARCH | Editorial structure, layout, information architecture, buyer education and experience methods |
| OPEN_DISCOVERY | Relevant sources beyond the registered library |

Select references independently for actual objectives.

Suitable cross-industry or cross-business-model
methods may be more useful than poorly matched
same-industry examples.

Research may cover naming, content organization,
product presentation, category architecture,
customer education, visual hierarchy, responsive
experience and commercial decision paths.

Use actual inspected pages or permitted verified
observations. Record sources, dates, methods,
limitations, transfer decisions and target locations.

Explicitly required references retain their original
acceptance and accountability requirements.

Do not inspect all 91 entries mechanically for
every assignment.

Do not copy competitor text, complete layouts,
images, technical facts or trust claims.

Registered websites are a research starting point,
not verified proof of ranking, traffic, conversion
or AI citation performance.

See the [shared library](shared/benchmarks/README.md)
and [objective-driven routing](shared/benchmarks/objective-driven-routing.md).

## Advanced Usage

Use the detailed templates when the assignment
requires a complete project brief or more explicit
research constraints.

<details>
<summary><strong>Article — advanced project prompt</strong></summary>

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

For English or Chinese, apply the required Humanizer.
For other languages, use an appropriate competent
language-specific editing method.

Follow the applicable editing stage with an
independent final quality review.

Avoid keyword cannibalization, repetitive content, unsupported
claims, fabricated sources and unverified search metrics.

Do not upload or publish without explicit authorization.
```

</details>

<details>
<summary><strong>Product — advanced project prompt</strong></summary>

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
relevant specialist and shared benchmark websites as separate research
sources. Select references by actual research objective.

Deliver seven product modules: Product Title, Short Description,
Product Features, Technical Specifications, Applications,
Product Detail Images, and Frequently Asked Questions.

Provide copy-ready Rank Math fields, keyword placement, verified internal
links, appropriate structured data recommendations, buyer-fit and inquiry
or purchase guidance, and individual filenames and ALT for supplied and planned images.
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

</details>

<details>
<summary><strong>Cluster — advanced project prompt</strong></summary>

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

Hand off supported article assignments to
$independent-site-article and industrial product assignments to
$independent-site-product-page when appropriate.
Handle supported category-page optimization within this Skill.

Do not invent URLs, search metrics, rankings or traffic data.
Do not write the article manuscript or modify the live website.
```

</details>

Supply only relevant project information.

Choose the publication and analysis languages
independently when the workflow supports it.

Use verified sources and authorized project,
keyword and commercial data.

Keep confidential project records outside
the public Skill repository.

No specific model, paid research provider
or CMS connection is required. Missing tools
limit the scope of verified findings.

## Quality Gates & Review

Quality review is evidence-based and bound
to the actual requested scope.

| Decision | Meaning |
| --- | --- |
| PASS | Applicable acceptance requirements are satisfied |
| REWORK | Material fixable findings remain |
| BLOCKED | Essential evidence, review or authorization is missing |

Each Skill retains its original decision contract.

Article editorial approval is separate from
technical status, including `TECH_PASS`,
`TECH_REWORK` and `TECH_NOT_CHECKED`.

Product records evidence, policy, language,
independent review, live technical checks,
indexing, citations and publication separately.

Cluster architecture approval does not establish
independent editorial approval of downstream copy
or successful live implementation.

A completed recommendation package is not evidence
of publishing, indexing, ranking, AI citations
or increased conversion.

### How an article moves through review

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

The coordinator can delegate to available
general-purpose subagents.

Installing a Skill does not automatically register
a fixed set of global subagents.

A host without an independent reviewer can
deliver useful drafts and self-review findings,
but must not claim independent final approval.

<details>
<summary><strong>Quality boundaries and required checks</strong></summary>

- Verify current primary sources and applicable official policies.
- Do not fabricate specifications, experience, citations or search metrics.
- Preserve evidence scope, units and qualifications during editing.
- Do not substitute plugin scores, keyword density or detector scores for review.
- Distinguish search access from model-training permissions.
- Distinguish observed, inferred, proposed and measured findings.
- Require separate authorization for publishing and production changes.
- Do not promise rankings, indexing, AI citations or conversion uplift.
- Do not guarantee AI-detector results.
- Do not replace necessary product, legal or engineering review.

</details>

See [quality gates](docs/quality-gates.md).

## Examples & Output Preview

### See a full example

The
[project management tool example](examples/project-management-tool-article/README.md)
demonstrates a complete synthetic article package.

<details>
<summary><strong>Browse individual output files</strong></summary>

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

</details>

The example is synthetic. Do not publish its fictional
brand, placeholders or specifications as real claims.

### Audience and style example

The [audience rewrite example](examples/audience-rewrite/README.md)
compares a textbook-style opening with an opening
adapted to an operations lead's actual decision task.

### Cluster architecture example

The [synthetic cluster example](examples/cluster-architecture-small-site/README.md)
shows a site inventory, cluster map, internal-link plan
and architecture report.

### What the output looks like

<p align="center">
  <img src="docs/assets/delivery-preview.png" alt="Rendered preview of a cluster map, keyword plan and SEO/GEO delivery sheet" width="1100">
</p>

Open the [SEO/GEO sheet](examples/project-management-tool-article/seo-geo-delivery.md),
[keyword plan](examples/project-management-tool-article/keyword-plan.csv)
or [image plan](examples/project-management-tool-article/image-plan.csv)
for the underlying example files.

## WordPress Handoff

- [WordPress publishing fields](docs/wordpress-fields.md): H1, SEO title, metadata, slug, excerpt, taxonomy, media, schema and CTA guidance.
- [Publishing checklist](docs/publishing-checklist.md): pre-publication and post-publication verification.
- [Example field pack](examples/project-management-tool-article/wordpress-fields.md): a concrete editorial handoff.

The Skills can propose CMS fields, replacement copy,
page layouts and implementation locations.

They do not write to WordPress by default.

Actual CMS changes require separate authorization
and a suitable supported connection or workflow.

## Compatibility & Data

- [Compatibility and requirements](docs/compatibility.md)
- [Data handling and permissions](docs/data-handling.md)
- [FAQ](docs/faq.md)
- [Architecture and packaging](docs/architecture.md)

Tool availability determines what a host can inspect,
render, measure, delegate, persist or implement.

Unavailable capabilities must be reported.

Repository validation and offline regression tests
do not prove actual agent behavior, live-site
visual audit quality or commercial outcomes.

## Project Layout

<details>
<summary><strong>Browse repository structure</strong></summary>

```text
catalog.json                     Module discovery and status

skills/
  independent-site-article/      Article v1.8.1
  independent-site-product-page/ Product v0.8.2 / Workflow V3.3
  cluster-architecture/          Cluster v0.5.1

shared/
  benchmarks/                    Canonical benchmark resources

examples/
  project-management-tool-article/
  audience-rewrite/
  cluster-architecture-small-site/

docs/                            Architecture and operating guides
scripts/                         Repository validation and maintenance
.github/                         Existing repository automation

CHANGELOG.md                     Version and change history
CONTRIBUTING.md                  Contribution guidelines
THIRD_PARTY.md                   Third-party attribution
SECURITY.md                      Vulnerability reporting
CODE_OF_CONDUCT.md                Community standards
LICENSE                          MIT license
```

Each installable Skill remains self-contained,
including its supporting references and templates.

</details>

## Development & Validation

<details>
<summary><strong>View validation and maintenance commands</strong></summary>

Run the library checks with Python 3.9 or later:

```bash
python3 scripts/validate.py
python3 scripts/sync_benchmarks.py --check
python3 scripts/validate_research_records.py --templates
```

Run the Product regression tests:

```bash
(
  cd skills/independent-site-product-page
  python3 -B -m unittest discover -s tests -p 'test_*.py' -v
)
```

For authorized benchmark library maintenance:

```bash
python3 scripts/sync_benchmarks.py --write
python3 scripts/sync_benchmarks.py --check
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for repository
maintenance and contribution requirements.

</details>

## Roadmap

| Workflow | Status |
| --- | --- |
| Article | Available |
| Product | Available preview |
| Cluster and category optimization | Available preview |
| Independent case-study workflow | Planned |
| Full UI/UX implementation workflow | Planned |

Existing-page UI/UX and CRO recommendations are
supported within the available Skills.

A dedicated redesign implementation workflow
is not currently installed.

See [roadmap](docs/roadmap.md) and [catalog](catalog.json).

## Community, Updates & License

- [Bug report](.github/ISSUE_TEMPLATE/bug_report.yml)
- [Feature request](.github/ISSUE_TEMPLATE/feature_request.yml)
- [Discussions Q&A](https://github.com/METAXGTSEOSEM/wordpress-content-skills/discussions/categories/q-a)
- [Show and tell](https://github.com/METAXGTSEOSEM/wordpress-content-skills/discussions/categories/show-and-tell)
- [Changelog](CHANGELOG.md)
- [Contribution guidelines](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Code of conduct](CODE_OF_CONDUCT.md)
- [Third-party attribution](THIRD_PARTY.md)
- [MIT license](LICENSE)

Remove credentials, customer names, private messages
and unpublished project information before sharing
examples or reporting issues.

An Issue or Discussion does not authorize publication
or changes to a live website.

The project uses evidence-based research and review,
primary search-policy sources and specified external
language-editing projects.

<p align="center">
  <strong>Star the repository</strong> to follow project updates
  or share it with independent-site, WordPress,
  SEO and GEO practitioners.
</p>
