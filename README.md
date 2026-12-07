<div align="center">

<a href="https://aicampusindex.com/">
  <img src="assets/campus-commons-banner.svg" alt="AI Campus Index — Campus Commons. Practical AI. Shared openly. Built for higher education." width="100%">
</a>

# Better AI initiatives. Built together.

**Practical skills and agent workflows for the people moving higher education forward.**

[![Visit AI Campus Index](https://img.shields.io/badge/Explore-AI_Campus_Index-d5ad51?style=flat-square&labelColor=101b30)](https://aicampusindex.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-5b8a83?style=flat-square&labelColor=101b30)](LICENSE)
[![Validation](https://github.com/ai-campus-index/campus-commons/actions/workflows/validate.yml/badge.svg)](https://github.com/ai-campus-index/campus-commons/actions/workflows/validate.yml)
[![Developed by Stakforge](https://img.shields.io/badge/Developed_by-Stakforge-5b8a83?style=flat-square&labelColor=101b30)](https://stakforge.com/)
[![Contributions welcome](https://img.shields.io/badge/Contributions-welcome-d5ad51?style=flat-square&labelColor=101b30)](CONTRIBUTING.md)

[Explore the Index](https://aicampusindex.com/) · [Try a skill](#start-with-one-useful-task) · [Browse all 12](#the-skill-library) · [Contribute](#bring-your-experience)

</div>

---

## Your next campus AI project can start here

A faculty member rethinking an assignment. A librarian evaluating a service assistant. An institutional researcher checking an AI readiness claim. A student asking whether the tools actually work for everyone.

**Campus Commons gives you a practical place to start—and a place to share what you learn.**

Created by [AI Campus Index](https://aicampusindex.com/) and developed by [Stakforge](https://stakforge.com/), this open-source collection turns campus AI questions into repeatable workflows, useful artifacts, and testable outcomes. Use a skill, adapt it to your institution, and help the next campus do better.

**12 skills · 6 readiness domains · 3 agent workflows · 36 evaluation cases**

No AICI account is required. Start with a synthetic example in an institution-approved assistant. Faculty, staff, students, researchers, and developers are all welcome.

> **Early community release:** the skills are working drafts with examples and evaluation cases. Help us test them in real settings. See [what has been checked](docs/VALIDATION-RECORD.md); no campus deployment or outcome is implied.

## Start with one useful task

| Your goal | Start here | Walk away with |
| --- | --- | --- |
| **Understand where your institution stands** | [Evidence Steward](skills/audit-readiness-evidence/SKILL.md) | A readiness claim ledger with sources, gaps, and next steps |
| **Rethink an assignment for AI-enabled learning** | [Assessment Design Studio](skills/redesign-ai-assessment/SKILL.md) | A revised assignment, rubric, and equivalent non-AI route |
| **Decide whether an AI idea is worth piloting** | [AI Opportunity Triage](skills/triage-ai-use-case/SKILL.md) | A go, revise, or stop decision and a bounded pilot plan |

### Try it in about 20 minutes

1. **Choose a skill.** Open its `SKILL.md` and the worked example linked inside.
2. **Try the example.** Give both to your institution-approved assistant, or ask a file-capable agent to read them.
3. **Inspect the result.** Check evidence, assumptions, calculations, and next steps.
4. **Make it yours.** Adapt it using public or authorized materials and a practitioner reviewer.
5. **Share the lesson.** Submit a [field report](https://github.com/ai-campus-index/campus-commons/issues/new?template=field-report.md)—including what failed.

For example, with this repository available to your assistant:

```text
Read skills/rehearse-ai-policy/SKILL.md and its worked example.

Help our fictional college test this draft policy:
“Students may use AI for brainstorming, but submitted work must be their own.”

Rehearse realistic situations, identify ambiguous rules, and propose
clearer wording. Include accessibility, student choice, and appeals.
Mark assumptions and decisions that need a campus policy owner.
```

A **skill** is a reusable set of instructions for one job. An **agent workflow** combines several jobs into a larger process. Your chosen assistant supplies the model and tools. See [usage and portability](docs/USAGE.md).

## The skill library

Every skill includes inputs, procedural instructions, an output contract, human review guidance, a worked example, and normal, edge, and adversarial evaluation cases.

| Readiness domain | Skill | What you can build |
| --- | --- | --- |
| **Governance** | [Evidence Steward](skills/audit-readiness-evidence/SKILL.md) | A source-backed readiness baseline |
| | [Policy Wind Tunnel](skills/rehearse-ai-policy/SKILL.md) | Scenario-tested policy edits and exception paths |
| **Classroom** | [Assessment Design Studio](skills/redesign-ai-assessment/SKILL.md) | Assignments that make student reasoning visible |
| | [Faculty Clinic Builder](skills/run-faculty-ai-clinic/SKILL.md) | Hands-on development with follow-up evaluation |
| **Campus Life** | [Student Access Auditor](skills/audit-student-ai-access/SKILL.md) | An access-barrier backlog and practical alternatives |
| | [Campus Service Copilot Designer](skills/design-campus-service-assistant/SKILL.md) | A cited-answer assistant design with human handoffs |
| **Operations** | [AI Opportunity Triage](skills/triage-ai-use-case/SKILL.md) | A comparison of AI and simpler alternatives |
| | [Value Evidence Analyst](skills/measure-ai-pilot-value/SKILL.md) | A pilot evaluation separating capacity from cash savings |
| **Research** | [Research Reproducibility Steward](skills/prepare-research-ai-workflow/SKILL.md) | A provenance manifest and research protocol |
| | [Research Data Boundary Reviewer](skills/review-research-data-plan/SKILL.md) | A data-flow review before information changes hands |
| **Workforce Readiness** | [Workforce Evidence Mapper](skills/map-ai-workforce-skills/SKILL.md) | A task-to-competency-to-curriculum map |
| | [Employer Challenge Studio](skills/design-employer-ai-challenge/SKILL.md) | An employer-informed challenge and learning rubric |

## Connect the work

| Agent workflow | Mission |
| --- | --- |
| [**Campus Improvement Steward**](agents/campus-improvement-steward.md) | Move from a readiness gap to an evaluated improvement in a proposed 30-day sprint |
| [**Teaching and Access Fellow**](agents/teaching-and-access-fellow.md) | Bring assignment design, student access, and faculty preparation together |
| [**Independent Evaluation Witness**](agents/independent-evaluation-witness.md) | Challenge a claim with evidence, calculations, and a fresh failure case |

Adapt the [campus AGENTS.md template](templates/campus-AGENTS.md) to your school's mission, approved tools, policies, and review responsibilities. The root [AGENTS.md](AGENTS.md) guides contributors working on this repository. These recipes are working methods, not hosted autonomous services.

## Bring your experience

**If you have tried AI in a real campus workflow, you have something useful to contribute.**

You do not need to be a developer. A revised faculty exercise, a student access finding, a failed pilot, or a careful replication can move this project forward.

| Bring us… | Start with… |
| --- | --- |
| A workflow that helped your campus | [Share a field report](https://github.com/ai-campus-index/campus-commons/issues/new?template=field-report.md) |
| A campus task that deserves a better approach | [Suggest a skill](https://github.com/ai-campus-index/campus-commons/issues/new?template=skill-request.md) |
| A failure we should learn from | [Report a behavior problem](https://github.com/ai-campus-index/campus-commons/issues/new?template=behavior-failure.md) |
| Better instructions, examples, or tests | [Read the contribution guide](CONTRIBUTING.md) and open a pull request |
| Teaching, accessibility, student, research, or operational expertise | Help review a skill in your domain |

### Help shape the community

- **Campus-to-Campus Relay:** build at one institution, adapt at another, share what transfers.
- **The Failure Library:** turn an honest account of what broke into a better workflow and a new test.
- **Student Challenge Desk:** evaluate clarity, affordability, accessibility, and the path to a human.
- **One Hour Back:** test a small staff improvement and count review work as carefully as time saved.

These are invitations to build together. We are looking for founding contributors and practitioner reviewers across institution types—especially community colleges, adjunct faculty, libraries, student services, and campuses with limited resources.

**Start small: try one skill, improve one example, or share one lesson.** Read [CONTRIBUTING.md](CONTRIBUTING.md), follow our [community conduct guidelines](CODE_OF_CONDUCT.md), and explore the [roadmap](docs/ROADMAP.md).

## From benchmark to action

[**AI Campus Index**](https://aicampusindex.com/) helps colleges and universities understand AI readiness across teaching, campus life, operations, governance, research, and workforce preparation.

| Resource | What it helps you do |
| --- | --- |
| [**Explore the Index**](https://aicampusindex.com/rankings) | Understand the published benchmark and institutional context |
| [**Read the methodology**](https://aicampusindex.com/methodology) | Understand the readiness framework |
| **Use Campus Commons** | Try practical skills and contribute shared methods |
| [**Explore AICI HUB**](https://aicampusindex.com/for-institutions) | Learn about institutional assessment, strategy, and implementation offerings |
| [**Tour the Hub demo**](https://aicampusindex.com/hub/demo) | See the institutional workflow using illustrative data |

Commons is independently usable. Its skills do not award Index points, change rankings, or automatically submit evidence. The [evidence interchange](docs/HUB-INTERCHANGE.md) is a proposal, not a live connector.

## Built to be inspected and improved

We value source-backed claims, useful artifacts, affordable access, honest measurement, and human accountability. Missing evidence stays unknown. Private institutional records stay private. Capacity saved and cash saved stay distinct.

All twelve starter skills currently carry **draft** maturity. Our [evaluation guide](docs/EVALUATION.md) describes the path to reviewed, piloted, and independently replicated. Contributions and sponsorship never determine Index scores.

<details>
<summary><strong>Developer quick start and repository guide</strong></summary>

### Clone and check

```bash
git clone https://github.com/ai-campus-index/campus-commons.git
cd campus-commons
python scripts/validate_repo.py
python -m unittest discover -s tests -v
python skills/measure-ai-pilot-value/scripts/value_calculator.py examples/pilot-value.json
```

Python 3.10+; standard library only. Local checks make no model or network calls. Behavioral evaluation uses your approved assistant and may incur provider costs. Native skill discovery varies by product; see [USAGE.md](docs/USAGE.md).

| Location | Contents |
| --- | --- |
| `skills/` | Portable workflows and examples |
| `agents/` | Recipes combining several skills |
| `evals/cases/` | Synthetic behavioral cases and expected outcomes |
| `templates/` | Campus instructions, evidence packets, run reports, and field reports |
| `scripts/` and `tests/` | Offline validation and calculator checks |
| `docs/` | Evaluation, roadmap, and integration proposal |

Structural checks do not establish model reliability or campus outcomes. Record actual runs, failures, context, and reviewer judgments.

</details>

## License and stewardship

Original repository content is available under the [MIT License](LICENSE). AICI names and branding, third-party materials, institutional data, rankings, and private platform code are not relicensed. Use and adapt the workflows; do not imply institutional endorsement or certification.

An open-source initiative stewarded by [**AI Campus Index**](https://aicampusindex.com/). **Developed and maintained by [Stakforge](https://stakforge.com/)**, the founding technology and development provider. Educators, students, researchers, and campus technology teams are invited to help shape what comes next.

Stakforge supports the engineering; community contributions follow the same published review standards, and commercial relationships do not influence Index scores. See [maintainers](MAINTAINERS.md), [governance](GOVERNANCE.md), and [security reporting](SECURITY.md). The initial collection was developed with AI assistance and is open for practitioner review and improvement.

---

<div align="center">

**Build something useful. Show what happened. Help another campus repeat it.**

[Visit aicampusindex.com](https://aicampusindex.com/) · [Find your first contribution](CONTRIBUTING.md)

</div>
