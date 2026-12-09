# Architecture method

## Evidence and scope

Record the sitemap or URL source, checked date, market, language, business model
and access limits. A sitemap shows URL presence, not page quality, traffic,
indexation or intent. If a page cannot be read, mark its metadata unknown rather
than inferring it from the URL.

Do not mix sites, brands, markets or languages in one architecture decision
without a recorded reason.

## URL normalization and scope

Inventory only after defining the canonical origin and normalization policy:

- use the canonical URL from the page or sitemap when it is available;
- normalize the host and scheme according to the site policy;
- remove fragments and tracking parameters used only for attribution;
- retain query parameters that change the rendered page;
- do not lowercase a case-sensitive path without evidence;
- keep one logical page per market and language;
- group translations through hreflang or a recorded market/language mapping;
- treat a product variant as a separate page only when it has a distinct,
  indexable intent and canonical URL.

Record excluded patterns and their counts: pagination, search results, tag and
author archives, attachment pages, feeds, APIs, account and checkout paths, and
other non-content URLs. Exclusion is not the same as deletion; record why the
pattern is outside the content architecture.

Keep redirected, noindex, retired and draft URLs in the inventory with their
status, but do not assign them to a normal cluster unless the record explains
the role. Follow the canonical target for normal cluster planning.

Global navigation links may establish discoverability
without proving meaningful cluster connectivity.

A missing contextual in-content link is not automatically
an orphan-page finding.

Distinguish actual discoverability, contextual support
and internal-link coverage before assigning orphan status.

## Controlled values

Use these values consistently in the CSV files:

| Field | Allowed values |
| --- | --- |
| Inventory `status` | `existing`, `draft`, `proposed`, `redirected`, `noindex`, `retired`, `unknown` |
| `page_role` | `pillar`, `cluster`, `product-category`, `product`, `comparison`, `case-study`, `faq-glossary`, `utility`, `unknown` |
| `business_value` | `high`, `medium`, `low`, `unknown` |
| `conversion_role` | `inquiry`, `purchase`, `lead-support`, `retention`, `none`, `unknown` |
| `evidence_status` | `available`, `partial`, `missing`, `unknown` |
| `orphan_status` | `not-orphan`, `orphan`, `unknown` |
| `priority` | `high`, `medium`, `low`, `unknown` |
| `cannibalization_status` | `none`, `potential`, `confirmed`, `resolved`, `unknown` |
| `link_type` | `pillar-to-cluster`, `cluster-to-pillar`, `sibling`, `guide-to-product`, `case-to-product`, `product-to-guide`, `other` |
| `link_status` | `proposed`, `live`, `missing`, `redirected`, `broken`, `unknown` |
| `target_status` | `existing`, `draft`, `proposed`, `redirected`, `noindex`, `retired`, `missing`, `unknown` |

Do not create local synonyms that break joins across inventory, cluster and link
files.

## Page roles

| Role | Job | Typical link direction |
| --- | --- | --- |
| Pillar / hub | Explain the category and route readers to sub-topics | Links to cluster pages |
| Cluster article | Answer one intent or decision | Links up to the pillar and to relevant siblings |
| Product / category | Support selection or purchase | Receives links from guides and comparisons |
| Comparison | Compare options on a like-for-like basis | Links to product, category and decision pages |
| Case study | Show a permitted, evidence-backed outcome | Links to the relevant application and product page |
| FAQ / glossary | Define a term or answer a narrow question | Links to the pillar or relevant cluster page |
| Utility / noindex | Serve a function or intentionally stay out of search | No normal cluster role; record why |

## Clustering rules

- A pillar should be useful without pretending to be every child page.
- A cluster page should solve one intent, not repeat the pillar.
- Product and category pages may sit inside a cluster, but their job is
  conversion or selection, not general education.
- Do not merge unrelated products into one cluster merely to reduce the URL
  count.
- Do not split one reader intent across several URLs to create more pages.

## Intent and keywords

One URL gets one primary planning intent and one focus
keyword. A secondary keyword should support the actual
page purpose.

Apply [intent and ownership](intent-and-ownership.md).
Shared technical terminology and related queries may
legitimately occur across different page roles. Without measured volume, distinguish observed buyer
terminology from unverified keyword hypotheses.

Provisional planning may continue where actual business,
content and intent evidence support the decision.

Do not describe unmeasured demand as verified.

When a keyword list is unavailable, state whether the cluster structure is based
on the sitemap, page copy, SERP research, owner priorities or a hypothesis.
Different sources support different confidence levels.

## Cannibalization decisions

Apply [intent and ownership](intent-and-ownership.md).

Preserve the existing controlled cannibalization statuses.

Distinguish possible intent overlap from confirmed
material adverse competition.

Select the least destructive supported action.

Prefer keeping useful differentiated pages when their
reader tasks and independent value justify them.

Evaluate content differentiation, improved internal
links or consolidation where appropriate.

Use canonicalization for supported duplicate or
equivalent URLs, not merely overlapping keywords.

Noindex, retirement, redirects and URL changes require
their own justification and implementation authorization.

Record affected URLs, owner, market, language, date,
evidence scope, status, rationale and unresolved limits.

## Priority

Prioritize by the reason the page is needed:

- high: blocks an important decision, product path or cluster; evidence is ready;
- medium: useful coverage with manageable evidence or dependency gaps;
- low: optional expansion or a page that should wait for better evidence.

Do not turn priority into a fabricated numerical SEO score. If the business
priority or evidence status is unknown, say so.

## Internal links

Plan links by reader movement, not by quota:

- discovery: pillar to cluster;
- diagnosis or education: cluster to pillar and useful sibling;
- selection: guide or comparison to product/category;
- proof: case study to application and product;
- conversion: product page back to the relevant support content.

Every link plan needs a source, target, anchor intent, link type and status.
Unpublished, redirected or missing targets stay pending or blocked.

## Review gate

The architecture plan is complete only when:

- the scope and source limitations are visible;
- canonical origin, URL normalization and exclusions are recorded;
- inventory rows have a role or unknown status;
- controlled values are used consistently;
- every relevant content page has a supported primary
  planning intent or an explicit evidence gap;
- material duplicate and competing-page findings
  have evidence-appropriate statuses and supported decisions;
- the cluster map identifies a suitable existing or
  proposed hub where useful, or explains why a separate
  pillar is unnecessary;
- priorities and dependencies have reasons;
- the link plan is usable and verified where access exists;
- actual orphan findings, contextual-link gaps and
  incomplete discovery coverage are distinguished,
  with appropriate proposed actions;
- the report separates observed facts, proposals and assumptions.

This is a content-architecture plan, not a technical crawl, indexation audit,
legal review or guarantee of search performance.

## Business-aware adaptive architecture

Apply [website intelligence](website-intelligence.md),
[architecture research](architecture-research.md) and
[adaptive clustering](adaptive-clustering.md).

Understand the actual business before defining page
roles, cluster boundaries or content opportunities.

Distinguish business taxonomy, navigation, URLs,
search intent and internal-link relationships.

A cluster may use an existing category, guide or
resource hub when it fulfills the necessary role.

Do not impose identical cluster sizes or page patterns.

Select benchmark methods by actual objective and
validate their contextual suitability.

Record observed research and proposed architecture
decisions separately.

Preserve accurate page roles, controlled values,
existing URL protection and evidence boundaries.

## Internal-link diagnostics

Distinguish four different architecture findings.

Actual orphan:

No discoverable internal inbound link was found within
an adequately inspected relevant crawl scope.

Use the existing orphan status only when supported.

Possible orphan:

The URL is known through a sitemap, export or other
source, but internal-link coverage is insufficient.

Record orphan status as unknown and explain the evidence.

Contextual-link gap:

The page has internal discovery links but lacks useful
relevant in-content support or cluster relationships.

Do not classify the page as an orphan for this reason.

Deep or weakly connected page:

The observed discovery path is unnecessarily difficult
or indirect for the relevant reader task.

Do not invent crawl depth or link counts.

Record the meaning and scope of inbound_link_count.
For compatibility, retain relevant in-content inbound
counts and record total observed internal inbound links
separately in the notes or report when available.

A zero contextual count does not establish a zero
total internal inbound count.

Preserve the existing orphan_status controlled values.

Distinguish live links from proposed improvements.
Verify target relevance, actual destination and status.

Do not place broken or hypothetical links into
publishable content as verified destinations.

## Commercial prioritization and dependencies

Use [adaptive clustering](adaptive-clustering.md)
to evaluate the actual business and reader need.

Consider business relevance, observed demand,
evidence readiness, current coverage, acquisition
or conversion role, implementation effort and
dependencies.

Do not prioritize purely by search volume.

For custom B2B products, a technically specific
low-volume opportunity may have meaningful commercial
value when supported by actual business relevance.

For consumer-commerce, consider product discovery,
selection, availability and buying or support needs.

For service businesses, consider qualified demand,
delivery scope and suitable decision information.

Use measured conversion, margin, inquiry and business
data only when accessible and appropriately scoped.

Do not fabricate numerical opportunity scores,
traffic projections, conversion forecasts or ROI.

Preserve the existing high, medium, low and unknown
priority values with explicit reasons.

## Category optimization and architecture boundaries

Apply [existing page optimization](existing-page-optimization.md)
for requested category-page optimization.

Preserve existing inventory and keyword ownership.

Assess relevant page overlap before changing targets.

Deliver scoped proposed category fields, copy,
headings, keyword placement and implementation guidance.

Preserve all controlled CSV values and schemas.

Architecture approval and proposed category copy
do not establish live implementation, technical success
or independent editorial approval.
