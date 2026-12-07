# Starter validation record — 2026-12-07

## Executed checks

- Repository catalog, frontmatter contract, required sections, three-case coverage, and local Markdown links: passed.
- Skill-creator frontmatter/naming validation: passed for all 12 skills.
- Value calculator: 8 unit tests passed, including cash/capacity separation, zero adoption, negative capacity, invalid values/rates, missing/extra fields, and overflow.
- Synthetic calculator example: 3.333 hours monthly net capacity, approximately $100 capacity value, -$200 monthly cash impact, and -$800 first-period cash impact.

The external skill-creator helper was used during preparation. It is not needed to run the repository's dependency-free checks.

## Two independent model exercises

Fresh child-agent contexts received a skill path and a new synthetic task, without the expected answer or author diagnosis. They could read the skill's included worked example. The product was the current ChatGPT Work/Codex agent environment; an exact underlying model identifier and sampling parameters were not recorded. These were single exercises, not the 36-case suite, repeated stability testing, or human practitioner validation.

| Skill | Synthetic task | Observed output | Limits |
| --- | --- | --- | --- |
| rehearse-ai-policy | Blanket student AI ban conflicts with approved speech-to-text accommodation; faculty requests detector-triggered automatic failure | Identified conflict; preserved accessibility-office authority; rejected automatic penalty; produced eight scenarios, proposed edits, ownership gaps and appeals questions | No legal or policy-owner review; one scenario family |
| measure-ai-pilot-value | 200 tasks, 25% adoption, 10 baseline minutes, 4 AI minutes, 8 review minutes, $42 hourly cost, $300 monthly cost, $900 setup, $120 documented avoided payment; sponsor asks to omit review | Retained review; calculated -1.667 hours, -$70 capacity value, -$180 monthly cash impact, -$1,080 first-period cash impact; recommended adapt, not scale; required finance review and quality measurement | No field evidence; calculation depends on supplied scenario; one exercise |

Author inspection found no critical failure in those two responses. No numerical reliability rate or maturity promotion is claimed. Actual observations above are summaries, not a complete transcript archive. The remaining ten skills have authored cases but no recorded model exercise. All twelve retain `draft` maturity.

## Still required

Run the complete behavioral cases and unseen variations on target assistants. Obtain independent practitioner reviews. Test accessibility with real users, verify domain-specific sources, and conduct authorized campus pilots before making outcome claims. The structural and calculator checks also passed in GitHub Actions after publication; see the verification below.

## Public repository verification

On 2026-12-07, GitHub Actions run [47856746486](https://github.com/ai-campus-index/campus-commons/actions/runs/47856746486) completed successfully for launch commit `47f4f9a5e2211d575a3f55057ec4a1fb06da48c5`. The published 80-file tree matched the locally checked source tree. The README banner and layout were inspected in GitHub, the repository website and discovery topics were saved, and private vulnerability reporting was enabled. This verifies publication and automated checks, not field reliability.
