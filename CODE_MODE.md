# Code Mode for WebCraft

Use the [web quality audit workflow](skills/web-quality-audit/SKILL.md) to gather comparable before and after Lighthouse JSON files. This opt-in local Python step compares saved reports. It does not initiate a browser session, change the existing router, run tests on a production site, or edit the site.

From the WebCraft source checkout, provide two trusted local report paths in order.

```sh
python3 scripts/quality_delta.py before.report.json after.report.json
python3 -B -m unittest discover -s tests -p test_quality_delta.py
```

In Codex, try the prompt below. In other clients, invoke their local Code Mode skill or provide the instructions directly.

> $code-mode Run the WebCraft quality delta on the two authorized Lighthouse JSON files I supplied. Cite both file hashes, name the measured regressions and flag any missing categories. Explain which checks need a manual follow-up. Stay read-only.

## Interpret the result

- Match the recorded final URL, Lighthouse version, form factor and selected test settings. Check the capture dates, journey state, authentication, browser, test conditions and run ordering separately. The script cannot prove that two captures represent the intended builds.
- Deltas equal after minus before. Category scores use 0–100 points and larger values are favorable. Lower LCP in milliseconds, CLS and transfer bytes are favorable. These are lab observations. Lab results cannot establish real-user INP, WCAG compliance or release readiness.
- An absent measurement becomes a gap. A runtime error, malformed input or scope mismatch prevents comparison. The script reads two regular JSON reports, each no larger than 24 MiB. Keep sensitive URLs, headers and raw artifacts local. The output contains source hashes and sizes, selected metrics and gaps.
- Exit 0 indicates complete selected evidence, including regressions. Exit 1 indicates missing evidence or an invalid invocation. Retain the original reports for verification. A category score in isolation cannot establish quality.

This is a fixed function in the source checkout. It requires no API credentials and is independent of the installed plugin package. Preserve the existing review, visual testing and publication gates. Skip this step to return to manual comparison.
