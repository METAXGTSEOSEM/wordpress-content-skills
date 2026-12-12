# Image SEO, accessibility and asset management

Map every supplied occurrence using [image SEO ledger](../assets/image-seo.csv), including hero, gallery, detail, component, application, drawing, factory, decorative and functional images. Preserve original order and name (unknown if not supplied). Provide publication-language ALT based on visible or reliably documented content and surrounding context; do not infer hidden internals, technical ratings or identities from watermarks. A repeated image can need different ALT in different contexts, or the same accurate ALT where context is identical. Do not force keywords or artificial synonym changes. For purely decorative or redundant images use empty ALT when appropriate; functional/link images describe purpose; complex diagrams need a useful equivalent description near the image. Consult the W3C decision tree and Google image guidance in the policy registry.

Provide detail titles/descriptions only for relevant detail images, not generic stock photos or decorative assets. Distinguish actual machine photos, CAD, renderings, illustrative/generated images and stock; no false factory labels. Flag image rights and watermarks. Never publish third-party or confidential images without appropriate rights/authorization.

For new uploads propose readable lowercase hyphenated filenames with real extension preserved, unique within target asset context. Do not change extension without conversion. Avoid overwrite: if proposed name collides with a distinct image, add a stable meaningful differentiator or short ID, not a keyword string. Preserve existing published image URLs by default; renaming/moving existing files needs URL/reference migration, redirects if appropriate and authorization. Do not rename or edit originals implicitly.

If actual bytes are available and authorized, compare SHA-256 for exact duplicates; use optional perceptual hashing only if a trusted tool is available, and treat matches as review candidates. Record exact/near/not checked separately, plus comparator and scope. Different files may depict the same image; same bytes do not prove improper reuse. Review context and rights before reuse or replacement. No invented hashes or visual duplicate findings.

For performance, recommend appropriate dimensions, responsive sizes, compression and supported formats (such as WebP/AVIF) only as relevant; verify actual image quality and layout. Do not impose a universal size or rename existing assets for a trivial SEO score. Do not claim measured Core Web Vitals from copy review.

## Mandatory filename and ALT delivery

For full product-page production and complete image SEO,
apply [adaptive image coverage](adaptive-image-coverage.md).

Map every supplied image in original order and plan the
complete intended page's image coverage.

Deliver filename and ALT records for additional planned
assets as well as supplied images.

Each user-facing image record must contain:

- Image number.
- Original filename, or unknown.
- Recommended SEO filename.
- Image role.
- Context-appropriate ALT.
- Detail title and description where relevant.

Provide ALT and the recommended filename together.

Use readable lowercase hyphen-separated filename stems
that describe the actual visible or documented image content.

Distinguish hero, detail, component, application, drawing
and other meaningful image roles.

Avoid repeated keyword-heavy filenames and arbitrary
synonym variation.

Preserve the real extension when known.

When the extension is unknown, provide the recommended
filename stem and mark the extension as unconfirmed.

Do not invent an original filename, extension or file conversion.

Existing published media URLs remain protected.

A recommended filename is not authorization to rename,
move, convert, replace or upload an asset.

Use a complete per-image table or clearly labeled
individual copy-ready records.

The filename and ALT are mandatory delivery fields,
not optional private research notes.

## Conditional visual asset delivery

Use the Product-specific activation rules in
[visual asset delivery](visual-asset-delivery.md).

Prioritize suitable original product assets.

Plan additional real images when they serve a distinct
page or buyer information need. Include the recommended
filename, provisional ALT, intended placement and
matching requirements for each planned asset.

Do not automatically expand missing-image
recommendations into AI-generation prompts.

Provide individually copyable Markdown generation
or editing prompts only within the explicitly
requested or authorized visual production scope.

When prompt delivery is activated, apply the
complete relevant visual quality requirements.

For imagery requiring authentic evidence,
recommend appropriate real-production methods.

Existing usable photographs do not require
regeneration.

Keep supplemental records associated with the
existing image IDs and preserve image-seo.csv.

Check actual produced visuals before claiming
visual verification.

## Planning and actual asset status

Keep supplied-image counts separate from recommended
publication-image counts. Do not impose a fixed gallery
size or treat the input count as a planning ceiling.

Record provisional filenames and ALT for planned assets.
Verify or revise them against the actual image before
publication.

Use supplemental records linked by the existing image IDs.
Preserve the image-seo.csv schema.
