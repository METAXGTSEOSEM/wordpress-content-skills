# Structured data and technical eligibility

Read relevant official Google Product documentation and Schema.org vocabulary in the [policy registry](../assets/policy-source-registry.csv). Valid vocabulary is not the same as Google rich-result eligibility. Inspect actual visible content and existing WordPress/Rank Math markup before proposing changes. Do not install schema plugins, inject duplicate nodes or modify production by default. A draft can recommend markup but cannot pass live validation.

| Page/use | Decision |
|---|---|
| Standard product with verified commercial information | Consider Product and applicable product snippet/merchant listing requirements separately; verify current eligibility |
| Quote-only custom product | Describe genuine product facts where appropriate; no invented Offer, price, availability, rating, GTIN or SKU; missing rich-result eligibility is acceptable |
| Actual variant family | Consider ProductGroup and variant markup only for a real relationship and applicable requirements; do not fabricate model variants |
| Engineering property | Use appropriate visible verified value; Schema.org additionalProperty/PropertyValue may describe a property, not guarantee display |
| Category, case, or service | Select suitable semantics only after classification; no false Product claims or forced offers |
| FAQ | Keep visible buyer FAQ; Google FAQ rich results retired in 2026; no default FAQPage schema. Other consumers may justify it only with verified purpose |

As verified in the 2026-12-07 baseline, Google product snippets require a qualifying review, aggregateRating or offers in addition to other applicable requirements; merchant listings require a purchasable product page. A quote-only product may lack rich-result eligibility. Never encode an unknown price as zero, or invent a review to meet a field requirement. Check the current detailed requirements before every eligibility claim.

Use consistent product identity, brand and verified model/identifier where present. Actual visible facts must match structured data. Never infer brand or manufacturer from a watermark, or convert a quote request to a fabricated price. Separate company credentials from product certification. Check existing Organization and BreadcrumbList nodes when relevant and avoid duplicate/conflicting definitions. Validate syntax and applicable platform eligibility separately; no claim of live rich results from a valid test. Technical checks, indexing and observed appearance remain distinct.
