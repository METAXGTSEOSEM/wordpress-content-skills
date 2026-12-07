# AI search platform references

Use current official publisher/crawler guidance in the [policy registry](../assets/policy-source-registry.csv). Do not claim a published ranking formula for systems that only explain crawler behavior. AI assistant citation and retrieval change over time. Keep search, user-triggered access, grounding, and training controls distinct. Only suggest robots/WAF changes after checking current official rules and obtaining owner intent; no automatic blanket allow/disallow.

| Platform | Relevant source and scope |
|---|---|
| Google Search AI features | [Google AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide): search foundations and helpful content; not a guarantee for standalone Gemini experiences |
| OpenAI ChatGPT Search | [OpenAI crawlers](https://developers.openai.com/api/docs/bots): distinguish search crawler, training crawler and user requests |
| Microsoft Bing/Copilot | [Webmaster guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) and [AI Performance](https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c): discovery, indexing, grounding/reporting; check current AI preferences before advising controls |
| Anthropic Claude | [Crawler policy](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler): distinct crawler purposes |
| Perplexity | [Crawler policy](https://docs.perplexity.ai/docs/resources/perplexity-crawlers): crawler vs user fetch, official verification guidance |

Google distinguishes traditional Search access, Search generative AI controls in Search Console, and the Google-Extended token for certain non-Search training/grounding uses; do not conflate them. Check the current official controls and availability for the site before recommending a change. OpenAI, Anthropic and Perplexity provide distinct crawler/fetcher identities. Verify exact current bot names and semantics before changing rules. Respect the user's preference for training access separately from search visibility. For Grok, DeepSeek, Meta AI or other platforms, find applicable verified official publisher guidance if requested; otherwise mark guidance not verified, not an invented ranking strategy or universal crawler instruction.

Improve entity consistency, machine-readable visible text, verified facts, meaningful original engineering information and genuine buyer answers. Use source provenance and direct definitions; do not force writing into a rigid chunk pattern or claim citations from format alone. For live verification inspect actual page and current rules, use authenticated platform data/logs if authorized, and distinguish observed citations from mere eligibility. A spoofed User-Agent or 200 response does not establish crawler identity/access, indexing or inclusion. Do not manipulate platform results or promise AI citation.
