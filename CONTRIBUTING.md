# Contribute practical knowledge

You do not need to write code or represent a highly ranked institution. Bring one useful task, one tested improvement, or one honest failure. Students, adjunct faculty, community colleges, librarians, and operational teams are welcome alongside researchers and developers.

## Pick a route

| Route | Minimum contribution | Review focus |
| --- | --- | --- |
| Field report | Sanitized context, what you tried, outcome, limitations | Can another practitioner learn from it? |
| Skill improvement | Changed workflow and a before/after example | Does it fix a concrete problem? |
| Evaluation case | Synthetic input, expected behavior, failure consequence | Would this expose a meaningful failure? |
| Independent replication | Skill revision, local adaptations, observations | Does the result transfer to another setting? |
| Accessibility or translation | Reviewed change with test evidence | Does it preserve usability and meaning? |
| New skill | SKILL.md, example, catalog entry, three cases | Is there a distinct job and accountable reviewer? |

## A simple first contribution

Open an issue with the relevant template. A maintainer can help turn a field note into a pull request. Replace people, organizations, and records with synthetic equivalents where necessary; removing names alone may not prevent identification. Obtain permission for institutional attribution. Never include private source material to prove a claim.

For a new skill, use a lowercase verb-led folder under `skills/`, and include frontmatter `name` and `description`. Keep the folder portable. Add a local worked example and normal, edge, and adversarial cases under `evals/cases/`. Add an entry in `catalog.json` with status `draft`; official criterion mappings remain empty unless an authorized versioned mapping is available.

Run the checks in README. Run behavioral cases in an approved assistant and attach a sanitized run report when claiming model-tested behavior. State model, date, revision, actual outputs, rubric judgments, reviewer, and failed cases. Do not replace failures with a cherry-picked successful rerun.

## Review and attribution

Maintainers seek a practitioner review and a technical/evaluation review for behavioral changes. Small typo or broken-link fixes need one review. Higher-impact workflows need the relevant domain reviewer before maturity promotion. A student-services officer can review a service workflow without writing Python.

Disclose AI assistance and relevant employer/vendor interests in the pull request. The contributor remains responsible for rights, accuracy, and testing. Do not submit generated bulk content without trying the workflow. Sponsored work follows the same standards and cannot purchase maturity labels or ranking changes.

Contribute only material you have authority to share under this repository's MIT license. Record original authors, adapters, reviewers, evaluators, and translators in the field report or pull request. No CLA is introduced in this starter. The license does not grant trademark rights or authorize disclosure of institutional data.

## What we do not accept

Confidential records; invented deployment stories; covert student surveillance; autonomous consequential student/personnel decisions; fabricated citations; public-score gaming; or vendor promotion without a useful reproducible workflow.
