# Private project state and continuity

Do not store user data in the public Skill or its install directory. If the user authorizes persistent state and the host can write files, choose a private workspace explicitly. Use a stable project ID based on user-confirmed brand identity and canonical site, with market/language segmentation for keyword ownership. Avoid raw domains as filesystem paths; normalize/sanitize identifiers without changing actual URLs. Record project scope, source permissions, URL normalization policy, language, market, checked dates, schema version and record ownership. If no site, use an explicit provisional project ID. Do not infer identities from unrelated memory or benchmarks.

Suggested private layout (not automatically created):

- `projects/<project-id>/profile.md and inventory.csv`
- `projects/<project-id>/keyword-ownership-map.csv and product-content-ledger.csv`
- `projects/<project-id>/policy-cache.csv and benchmark-notes.md`
- `projects/<project-id>/products/<product-id>/<revision-id>/evidence.csv, keyword-plan.csv, image-seo.csv, internal-link-plan.csv, draft-v1.md, edited-v2.md, review.md`
- `projects/<project-id>/performance-ledger.csv and revision-log.csv`

Use a stable product ID independent of mutable slug and a new revision ID per task. Use claim IDs scoped to project/product/revision; record source locator and access limitations, not raw confidential drawings in a public output. For product content use project ID + product ID + revision; for ownership use project + market + language + normalized keyword + primary intent. Distinct candidate/draft owners may coexist; do not overwrite an established published owner silently. Image ID identifies source asset plus occurrence/context; duplicated bytes may be legitimate. Keep status DRAFT, APPROVED, PUBLISHED, RETIRED or UNKNOWN. PUBLISHED requires actual observation or authorized verified confirmation, not a generated draft.

Read only the matching project; on brand/domain change ask about conflicts and isolate state. Reuse evidence within its scope and currentness, with recheck when changes or conflicts arise. New product: read current inventory and ownership, build a candidate revision, review, propose changes, then persist only with permission. Existing product: preserve original URL and prior revision; use compare-and-update with version/last-reviewed checks. Keep history of owner changes, reasons and old/new values. On conflict, stop overwriting and reconcile with user. Use temporary files and atomic replacement when supported; avoid concurrent blind writes; do not delete prior records by default.

Use blank distributed templates, not live records. Migrate v0.2.0 CSV by column names to a new private copy; preserve original files, populate new identifiers/statuses only from confirmed context, flag missing fields, do not overwrite or invent dates. If no authorized storage, return a proposed ledger delta in the final review and state that continuity is session-only. No claims of persistence unless a write actually succeeded. Protect credentials and confidential customer data; do not expose private evidence in public sources, outputs or git commits.
