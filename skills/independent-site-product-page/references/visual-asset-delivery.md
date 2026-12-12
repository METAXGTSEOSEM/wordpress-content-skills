# Visual asset planning and prompt delivery

## 1. Purpose and scope

Treat images as editorial, technical and commercial
information assets rather than decorative filler.

Choose image subjects, quantities, placements and
formats according to the actual content, audience,
business model, available evidence and page layout.

Do not prescribe fixed image counts, fixed visual
sequences or universal aspect ratios.

Support product photographs, application scenes,
technical details, diagrams, comparisons, charts,
infographics, editorial illustrations and other
appropriate visual formats.

Preserve the original workflow's image mapping,
accessibility, evidence, copyright, authorization
and published-media URL protections.

## 2. Two-layer visual asset delivery

For each new or replacement visual asset required
by the content, provide two distinct instructions.

### A. Direct asset instruction

Explain to the human operator:

- Exact visual subject.
- Asset type and intended use.
- Article section or product-module placement.
- Reader question or commercial purpose.
- Required visible elements.
- Preferred viewpoint, framing and detail.
- Actual source material or reference assets needed.
- What must remain accurate and unchanged.
- Whether real photography, verified technical
  material, AI illustration or another method
  is the appropriate production route.

Do not provide vague requests such as
"add a product image" or "insert a factory photo".

### B. Copy-ready AI image prompt

Proactively provide an individually copyable
Markdown prompt for every required new visual
that is suitable for AI generation or editing.

Use one separate fenced Markdown code block
for each image prompt.

Do not combine unrelated image prompts into
a single paragraph or one large prompt block.

Use descriptive Markdown headings appropriate
to the asset type.

Prompts must be sufficiently self-contained
for use in a separate image-generation tool,
with necessary reference assets identified.

When generation is unsuitable, explain why
and provide a concrete photography, drawing,
design or data-visualization production brief
in an individual Markdown code block instead.

Existing usable photographs do not need an
invented generation task.

For an existing asset that requires no changes,
record reuse and its actual suitability.

For requested or recommended visual edits,
provide a separate edit prompt and identify
the original asset and protected attributes.

Prompt delivery does not authorize generation,
editing, conversion, renaming or uploading.

## 3. Prompt content and visual intelligence

Use only relevant elements for the actual
asset type.

For photographic, rendered and illustrative
visuals, consider:

### Subject and visual objective

- Primary subject and intended audience.
- Exact visual purpose.
- Important surrounding objects and context.
- Reference-image fidelity requirements.
- Foreground, middle ground and background.

### Camera and perspective

- Camera position and viewing direction.
- Front, side, rear, overhead or three-quarter view.
- Eye-level, high-angle or low-angle perspective.
- Wide, medium, close-up or macro framing.
- Suitable focal length or lens characteristics.
- Perspective and depth-of-field requirements.

Specify focal length only when useful.
Avoid arbitrary camera settings for diagrams,
charts and non-photographic visual assets.

### Composition and visual hierarchy

- Subject placement and framing.
- Negative space and layout requirements.
- Separation of the subject from the background.
- Visibility of required structural details.
- Cropping protection for important components.
- Relevant desktop or mobile layout considerations.

### Details and highlights

- Relevant material textures.
- Mechanical or structural relationships.
- Visible components and connections.
- Distinctive technical or commercial details.
- Product-specific visual characteristics.
- Appropriate application or environmental context.

Do not invent product characteristics to make
a visual appear more impressive.

### Lighting and quality

- Suitable lighting direction and softness.
- Natural shadows and realistic reflections.
- Appropriate sharpness, clarity and contrast.
- Controlled depth of field where useful.
- Clean edges and readable visual details.
- Suitable photographic or illustrative style.

Adapt these elements to the actual visual
objective rather than repeating generic quality
phrases across every image.

### Multiple views and motion language

Use complementary angles when multiple images
serve different reader needs.

Examples include an overall view, side view,
installation view and component close-up.

Do not require multiple angles for every asset.

Do not combine incompatible viewpoints into
a single image unless a multi-panel layout is
explicitly intended.

For still images, describe camera position,
perspective, framing and dynamic composition.

For explicitly requested video assets, relevant
camera movements may include dolly, tracking,
pan, tilt or orbit.

Do not describe actual camera movement as a
required property of a static image.

Video production is outside the normal image
delivery scope unless separately requested.

## 4. Diagram, chart and typography rules

Adapt prompts and production briefs for
non-photographic assets.

For technical diagrams:

- Use coherent geometry and clear connections.
- Preserve verified component relationships.
- Use clean lines and readable annotations.
- Avoid misleading dimensions or invented internals.
- Distinguish conceptual diagrams from engineering
  drawings or validated technical documentation.

For comparison graphics:

- Maintain comparable scale and viewpoints where
  scale or visual comparison matters.
- Highlight actual supported differences.
- Do not imply unsupported performance superiority.

For process diagrams:

- Use correct sequence and relationships.
- Avoid ambiguous or disconnected arrows.
- Keep labels readable and logically placed.

For data charts:

- Use actual verified data only.
- Preserve units, values and relevant scales.
- Do not invent numerical values.
- Prefer deterministic charting or design tools
  when exact values and labels are important.

For embedded text:

- Specify exact authorized wording when necessary.
- Require readable spelling and clean typography.
- Avoid distorted letters, garbled symbols and
  fabricated logos or certification labels.
- Avoid unnecessary embedded text.
- Prefer text-free visual generation followed
  by controlled typography when exact wording
  cannot be reliably generated.

Do not claim that a prompt guarantees correct
rendered text or technical geometry.

## 5. Hard visual constraints

Apply relevant constraints to each individual
generation or editing prompt.

Prevent:

- Warped geometry and distorted proportions.
- Broken or impossible mechanical connections.
- Duplicated or missing structural components.
- Melted edges and incoherent materials.
- Incorrect reflections or inconsistent perspective.
- Unreadable typography and distorted symbols.
- Unsupported ratings, dimensions or specifications.
- Fabricated company logos, certifications or labels.
- Misleading operating conditions and visual claims.
- Unnecessary clutter, blur and irrelevant objects.

For real-product imagery, preserve documented
equipment identity and visible structural details.

Do not invent hydraulic cylinders, electrical
systems, safety devices, attachments, customer
installations or factory operations.

Do not claim hidden components or engineering
properties are confirmed merely because they
appear in generated imagery.

Use generated or heavily modified visuals as
clearly identified illustrations when appropriate.

Never substitute a generated image for required
authentic product, factory, customer, inspection,
certification or operational evidence.

Do not use third-party or confidential material
without appropriate rights and authorization.

## 6. Aspect ratio and resolution

Specify the intended width-to-height ratio
and recommended pixel dimensions for every
planned visual asset.

Select according to placement, subject geometry,
responsive layout and available production tools.

Illustrative recommendations:

| Ratio | Example dimensions | Typical use |
| --- | --- | --- |
| 16:9 | 1920 x 1080 | Wide hero, application scene |
| 9:16 | 1080 x 1920 | Vertical or mobile visual |
| 4:3 | 1600 x 1200 | Technical detail, diagram |
| 3:2 | 1800 x 1200 | Product or factory photography |
| 1:1 | 1200 x 1200 | Square detail or gallery |
| 4:5 | 1600 x 2000 | Portrait-oriented product visual |
| 21:9 | 2520 x 1080 | Wide equipment or production line |

Other ratios may be used when better suited.

These dimensions are recommendations, not
mandatory export sizes or evidence of actual
image resolution.

Preserve existing assets when their dimensions
already serve the intended purpose.

Do not stretch images to force an aspect ratio.

Use appropriate cropping, padding or authorized
background extension without distorting
protected product geometry.

Record actual dimensions separately from
requested dimensions when available.

## 7. Filename and ALT delivery

For every supplied or planned image, retain:

- Stable image ID or image number.
- Original filename, or unknown/not yet created.
- Recommended descriptive local filename.
- Actual extension, or explicit unconfirmed status.
- Context-appropriate publication-language ALT.
- Decorative or redundant-image rationale
  when empty ALT is appropriate.

Use readable lowercase hyphen-separated
filename stems.

Describe actual image subject and purpose.

Include meaningful angle, role or view
identifiers where they distinguish assets.

Aspect-ratio identifiers may be used when
helpful for managing genuine image variants,
but are not an SEO requirement.

Do not force the focus keyword into every
filename or ALT.

Do not invent file extensions or claim a
format conversion has been performed.

Provide a recommended filename stem when
the actual extension is unknown.

Keep extension uncertainty separate from
the copy-ready filename value.

Preserve existing published media URLs.

For proposed or generated images not yet
inspected, label the ALT as provisional.

After inspecting the actual produced asset,
revise ALT to match what is visibly present.

Functional and complex images must retain
their existing accessibility requirements.

## 8. User-facing delivery format

For each required new image, deliver:

### IMG-XX — Descriptive asset name

- Placement:
- Purpose:
- Asset type and actual/planned status:
- Direct asset instruction:
- Required references:
- Recommended aspect ratio:
- Recommended pixel dimensions:
- Original filename:
- Recommended local filename:
- Extension status:
- ALT text and verification status:

### Copy-ready visual prompt

Provide a separate Markdown fenced code block
containing the applicable visual generation,
editing or production instructions.

Use the user's requested working language
for asset instructions and prompt delivery.

When another prompt language would be useful,
follow the user's preference or provide a
clearly identified alternative.

Preserve the publication language for ALT.

Do not force the same prompt structure onto
photography, charts, diagrams and typography.

Provide a compact final image summary with:

| ID | Placement | Filename | Ratio | Dimensions | ALT | Status |
| --- | --- | --- | --- | --- | --- | --- |

Keep these records within the existing image
delivery section.

Do not create unnecessary new public content
modules.

Use the existing CSV image IDs to associate
the supplemental Markdown image records.

Do not silently change existing CSV schemas
or migrate private records.

## 9. Review and actual asset verification

Check planning completeness for every
required new asset.

Verify that each planned image has a concrete
direct instruction and an appropriate copy-ready
prompt or alternative production brief.

Check ratio and dimension consistency.

Check filename and ALT completeness.

When the produced image is available, verify
actual visual quality, geometry, identity,
readable text, composition, technical details,
rights and consistency with the content.

Reject or revise material visual errors.

Do not mark an ungenerated or uninspected
image as visually verified.

Distinguish a complete image plan from
completed and verified image assets.

A missing required prompt or incomplete
asset plan requires REWORK for the affected
image planning deliverable.

Pending generation or visual inspection
must remain visible in the asset status.

It does not automatically invalidate an
otherwise complete editorial planning task.

Preserve all original factual, editorial,
independent-review and publishing requirements.

## Product-specific integration

The following Product-specific activation rules
govern when the common visual planning and prompt
requirements apply to product-page assignments.

They do not change the Article workflow.

### Mode 1: Original assets first — default

Prioritize actual user-supplied product photographs,
technical drawings and verified application images.

Preserve every supplied-image occurrence and its
original order.

Continue to provide the mandatory per-image
filename, contextual ALT and applicable detail
title and description.

Use suitable existing assets directly.

Apply [adaptive image coverage](adaptive-image-coverage.md)
for full product-page production and complete image SEO.

Plan suitable real-asset coverage beyond supplied
reference images when the page requires it.

Do not automatically generate AI image prompts for
routine product creation, optimization or image SEO.

Do not add prompts merely to satisfy a checklist.

### Mode 2: Material visual gap analysis

Assess the intended page's full image coverage
during routine full-page production.

Identify additional visual subjects when they improve
technical understanding, buyer decisions or page quality.
Do not impose a fixed number of additional images.

Recommend the actual asset needed, its intended
placement, purpose, suitable viewpoint and
important visible details.

Prioritize real photography or verified technical
material when actual equipment evidence is needed.

Keep default gap recommendations concise.

Deliver a recommended filename and provisional ALT
for every planned visual, including real photographs
that the user may already have in an offline library.

Record intended placement and verification status.
Do not treat an unseen asset as inspected.

A missing photo does not automatically activate
AI generation or detailed prompt delivery.

If the available assets are sufficient, do not
invent additional visual requirements.

### Mode 3: Original asset enhancement

Activate when the user requests image editing,
enhancement, background replacement, authorized
extension or another relevant visual modification.

Provide an individually copyable Markdown editing
prompt when prompt delivery is requested or forms
part of the authorized visual production scope.

Identify the actual source asset and protected
equipment geometry, visible components, markings
and other relevant attributes.

Distinguish prompt delivery from actual editing.

Do not claim that editing has occurred when only
an editing instruction has been delivered.

### Mode 4: AI-assisted visual production

Activate detailed generation prompts only when:

- The user explicitly requests generation prompts.
- The user requests a synthetic or illustrative visual.
- The user authorizes AI-assisted asset production.

Apply the complete common visual standard when
this mode is active.

Provide the direct asset instruction, individually
copyable Markdown prompt, relevant camera and
composition guidance, visual constraints,
recommended ratio and dimensions, filename and ALT.

Use a real-production brief instead of synthetic
generation when authentic evidence is required.

Do not invent unsupported alternative equipment
designs as actual views of the same product.

Keep synthetic illustrations separate from actual
product evidence.

### Activation and scope protection

A recommendation to acquire additional real
photographs is not generation authorization.

The absence of AI-generation prompts is not
an omission or review failure when prompt
delivery has not been activated.

The Product-specific activation rules take
precedence over the common prompt requirements
for routine product-page assignments.

Once detailed prompt delivery is activated,
all applicable common visual quality and
verification requirements remain mandatory.

Preserve actual product identity, geometry,
evidence, rights and existing media URLs.

Do not alter the seven product content modules
or five delivery blocks.

Keep gap recommendations and activated visual
prompts inside Block 4: All image SEO.

Preserve existing image-seo.csv fields.

Do not infer authorization to generate, edit,
rename, convert, upload or publish assets.
