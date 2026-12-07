# Evidence interchange — proposal, not an API

Commons is useful without an AICI account. Its first integration surface is a human-readable evidence draft. There is no live Hub connector, upload endpoint, automated submission, rubric synchronization, or scoring integration in this repository.

## Contract

Use `templates/evidence-packet.json` for a synthetic example. Version `commons-evidence-draft/0.1` is a community format; it is not an existing Hub API schema. A future adapter must translate and validate explicitly.

Required concepts: institution label; classification; draft status; domain; claim; source IDs and dates; implementation status; support status; limitations; owner; reviewer status; next action; skill version. `methodology_version` and `criterion_id` remain null until a verified authorized mapping is supplied. Do not infer criteria from similar display names.

Allowed domains: classroom, campus, operations, governance, research, workforce. Implementation status is planned, pilot, deployed, or retired. Evidence support is supported, partial, contradicted, or unknown. These community terms may differ from a platform's enums; never send them directly without a reviewed adapter.

## Human handoff now

1. Produce a local draft from public, synthetic, or approved private inputs.
2. Have the institutional owner check claims, evidence classification, and source permissions.
3. Transfer only the approved summary and appropriate source references through the institution's existing authorized workflow.
4. Keep private evidence private and preserve the distinction between institutional assessment and published Index results.

The skill does not promise an import or upload capability in any AICI product. Public release of a field report is a separate decision from internal evidence review.

## Future adapter acceptance criteria

Use an explicitly approved, versioned API contract; scoped credentials; server-side organization and role checks; allowlisted fields; idempotency; draft-only writes; a review diff; audit history; retention/deletion rules; and clear failure recovery. Test cross-tenant denial, stale rubric rejection, duplicate retries, injection text, and unauthorized publication. Never write to published ranking data. Browser automation with an administrator session is not an acceptable substitute for a permissioned integration.
