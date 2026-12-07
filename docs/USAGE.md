# Using the skills

## Without coding

Open one skill's `SKILL.md` and `references/example.md`. Supply their text to an institution-approved assistant with the example request. For the value skill, use the supplied arithmetic example or have a technical colleague run its script. Evaluate the output before using campus data. The skill does not grant access to files, accounts, tools, or campus systems.

## With a coding or file-capable agent

Open this repository in your approved environment. Ask: “Read `skills/audit-readiness-evidence/SKILL.md` and its example. Audit the following synthetic claim packet. Return the specified ledger and unresolved questions.” Read the root `AGENTS.md` for repository work; adapt `templates/campus-AGENTS.md` for a separate institutional workspace.

## Native skill support

The directories follow the open Agent Skills layout: required `SKILL.md` with name and description, plus relative resources. Optional `agents/openai.yaml` provides display metadata. Use your assistant's current documented installation mechanism if it supports this format. Do not assume copying to this repository's `skills/` makes the skills discoverable everywhere. Do not replace an existing institutional AGENTS.md blindly; merge the relevant guidance.

The text workflows are designed for portability; universal model compatibility has not been tested. Prompts, tool availability, context windows, and product permissions can change behavior. Record the exact model, date, skill commit, input, and review result when evaluating.

## Offline scope

Repository validation and the value calculator use only local files and Python's standard library. They neither call a model nor browse the web. A workflow requiring current external facts needs approved source access; if unavailable, report the limitation and work from supplied evidence.

## Sources

- Agent Skills specification: https://agentskills.io/specification (reviewed 2026-12-07).
- AGENTS.md format: https://agents.md/ (reviewed 2026-12-07).

These sources document formats, not the quality of the campus workflows.
