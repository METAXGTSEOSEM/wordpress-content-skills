# Unicode tree diagram and publishable content separation

## Scope

Use Unicode Tree Diagrams for user-facing outlines,
heading audits, structural comparisons and hierarchical
architecture plans when those deliverables apply.

This standard governs presentation only. Preserve
the original workflow, scope, approval requirements,
content modules, delivery blocks and evidence rules.

Do not introduce an outline stage into a task that
does not otherwise require one.

## Tree syntax

Place each tree in a separate fenced text code block.

Use the following characters consistently:

- `📂` identifies the root.
- `┃` continues an open ancestor branch.
- `┣━` introduces a non-final sibling.
- `┗━` introduces the final sibling.

Number first-level modules sequentially using two
digits: 01, 02, 03, and so on. Extend the number
naturally when more than 99 modules are required.

Do not add planning numbers to lower-level nodes.

Use spaces, never tabs. Use a three-character
ancestor prefix: `┃  ` for an open branch and
three spaces for a completed branch.

Preserve ancestor connections, sibling order and
consistent indentation.

Do not substitute ordinary Markdown lists or
the thin-line tree characters for this format.

## HTML heading semantics

For page heading trees, retain the actual or proposed
HTML heading level before each heading's text.

Use H1, H2, H3, H4 and other applicable levels
according to the actual document structure.

For a single primary H1, the heading can identify
the root. Use a neutral document root when the
observed structure contains multiple H1 elements,
no H1, or another irregular hierarchy.

Do not invent headings, promote observed heading
levels, or silently repair the current-state tree.

Preserve actual heading text, order and irregularities.
Identify template-generated headings separately
where relevant and supported by evidence.

Do not force unnecessary heading levels.

Mark non-heading planning nodes explicitly, such as
[Image], [Table], [Internal link] or [Content note].

Do not represent these nodes as HTML headings.

For site architecture and topic clusters, preserve
the actual relationship type and page roles.
Do not assign HTML heading labels to URL hierarchies
unless those labels describe actual page headings.

## Illustrative outline

```text
📂 H1: Hydraulic Lift Table Selection
┃
┣━ 01 H2: Load Requirements
┃  ┣━ H3: Load Capacity
┃  ┣━ H3: Load Distribution
┃  ┗━ [Image] Load distribution diagram
┃
┣━ 02 H2: Installation Options
┃  ┣━ H3: Pit-Mounted Installation
┃  ┗━ H3: Floor-Mounted Installation
┃     ┣━ H4: Space Requirements
┃     ┗━ H4: Access Requirements
┃
┗━ 03 H2: Frequently Asked Questions
   ┣━ H3: How is capacity determined?
   ┗━ H3: Can the platform be customized?
```

The example demonstrates formatting only.
It does not prescribe article coverage,
heading counts or section order.

## Current and proposed structures

When substantive structural optimization requires
before-and-after heading trees, deliver the current
and proposed trees in separate text code blocks.

Identify their status outside each tree.

Use actual inspected headings for the current tree.
Disclose unavailable evidence and incomplete scope.

Use proposed headings for the revised tree.
Keep proposed changes distinct from implementation.

## Publishable content separation

Tree diagrams are editorial planning and analysis
artifacts. Keep them outside publishable content.

Convert approved heading plans into the normal
semantic heading format required by the original
workflow and target publishing system.

Do not copy the tree root marker, branch characters,
planning numbers, indentation prefixes, or literal
H1:, H2:, H3:, H4: and equivalent planning labels
into publishable headings or body copy.

Keep outline annotations, image prompts, keyword
placement instructions, internal-link planning notes
and review records outside publishable copy.

Preserve actual reader-facing links, citations,
source summaries, captions, specifications,
meaningful numbers and legitimate numbered headings.

Do not remove numbers or symbols that genuinely
belong to the reader-facing subject matter.

Preserve the original WordPress H1 handling.
Do not add a duplicate H1 when the page title
already supplies it.

The user must be able to copy the publishable
content without manually removing planning markers.

For Product, keep applicable tree diagrams in the
existing analysis or review blocks. Do not add a
sixth delivery block or place planning markers
inside the seven publishable content modules.

For Cluster, keep architecture trees separate from
copy-ready category content and SEO fields.

## Acceptance check

Before final delivery, inspect the actual tree output
and the exact publishable content, where applicable.

Verify:

- Correct root, branches, numbering and indentation.
- Accurate heading levels and parent-child relationships.
- Explicit identification of non-heading planning nodes.
- No planning-only tree markers or labels in publishable copy.
- No unintended changes to the approved content structure.
- Original delivery formats and approval gates remain intact.

Correct applicable formatting failures before delivery.

An unresolved formatting failure requires REWORK
for the affected deliverable under its existing review
contract.

This check does not replace factual, technical,
language or independent review.

Repository validation does not establish actual
agent compliance or successful CMS implementation.
