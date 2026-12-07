# Test instructions and scope

Run from the Skill directory using Python 3.10 or later (standard library only):

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
```

Optional helper examples (synthetic input):

```sh
python3 scripts/product_checks.py convert 160 metric_tonne us_short_ton
python3 scripts/product_checks.py check tests/fixtures/structured-record.json
```

The helper checks explicit fields only: conversions of supported mass and length units, exact file hashes, missing image/ALT records, structured fact changes, URL migration fields, unsupported factual claim records, verified-link flags, project/owner conflicts and inconsistent approval status. It does not verify that labels or evidence are true, compare actual prose, execute Humanizer, crawl a site, evaluate keyword intent, or judge independent review. A no-error result is not editorial approval. The fixture uses a reserved invalid domain and synthetic assertions only; never treat it as verified live data or publish it.

Use [manual behavior tests](behavior-tests.md) and [reproducible host fixtures](fixtures/host-scenarios.md) for end-to-end tests in a compatible host. Run each with the exact input, record host/model, date, Skill version, tools, output, reviewer and actual PASS/FAIL/NOT_RUN. Store real project materials and outcomes in an authorized private workspace. Repository validation checks packaging, not behavior. Do not label the Skill behavior-tested until actual scenarios and independent reviews have been completed.
