# quantum-safe-discovery

Open the project root in Bob and start a new session. See [Bob skills](https://bob.ibm.com/docs/shell/features/skills). Copy this directory into .bob/skills/ to reuse it. For other clients try .agents/skills/ or .claude/skills/. Interactive compatibility remains unverified.

Ask “Scope a quantum-safe review for a fictional API” or “Resume the cryptographic inventory interview.” The assistant conducts the [IBM-based checklist](references/source-map.md). The local utility validates, persists and exports records. Use sanitized inputs only. There is no automatic secret detector. The utility works offline. The AI client follows its own data processing rules.

## Operations

Set S as shown in the [quick start](../../../tools-evaluations/consulting-automation/README.md#five-minute-demo). Run python3 "$S" followed by an operation and an ID containing ASCII letters, digits, underscores or hyphens.

- init case1 creates assessments/case1/state.json and rejects existing IDs. Add --demo for synthetic data.
- resume case1 displays scope, gaps and next question. Read state.json for details.
- save case1 reads full JSON from stdin. Keep updated_at from the latest read. Example after editing a sanitized copy outside the repository, python3 "$S" save case1 < /private/path/revision.json. Avoid concurrent edits.
- validate case1 checks catalog, references and evidence. export case1 regenerates derived files. Reserve the output directory for this utility. Exit codes are 0 for success, 1 for data or file errors and 2 for invalid arguments.

## Schema v1

See the [complete example](../../../tools-evaluations/consulting-automation/expected/state.json). Fields are strings unless stated otherwise. Dates use YYYY-MM-DD and updated_at uses UTC ISO format. assessment includes scope, environments and exclusions (the last two are lists), language en by default with legacy es accepted, status active/paused/complete, domains pending/reviewed/excluded with reasons for exclusions, and next_question_id or null. history holds date, ID, previous reference and correction reason.

Use a unique asset_id per environment. scope_status is in/excluded. review_status is pending/partial/complete. source_refs and routes are lists. For Explorer include repository, revision, language and compatibility. dependencies links two IDs by purpose. Each use has an answers list. evidence_status accepts verified with reviewed set to true, a date and source, declared, conflicting with multiple sources, unknown with a null value, or not_applicable with a reason. For unknown or conflicting answers add an open action with the question ID in gap and the same asset. Set status to closed after resolution. Mark missing owners as unassigned.

Evidence coverage counts verified answers over 35 fields per known use including pending fields, less justified exclusions. Interview coverage counts complete in-scope assets over known in-scope assets. Completion requires at least one use, every question addressed and review_status complete. Undiscovered uses can understate remaining work. N/A indicates a zero denominator. Review evidence and exclusion reasons manually.

## QSCM kickoff

For a Quantum Safe Cryptography Manager (QSCM) kickoff, confirm the target release, lab access, first approved evidence source and decision owner. Use qscm-scope.csv as a manual planning worksheet. Review every in-scope asset, its outgoing dependencies and open asset actions. Check follow-ups.csv separately for domain actions. Keep exclusions in assets.csv. Never upload these files automatically or claim a supported import.

Use qse-scope.csv for accessible source only. If an owner reports a legacy TLS constraint, ask where each session terminates, who owns certificates and whether a native upgrade is planned. Record a Quantum Safe Proxy feasibility question as a CONFIG_REVIEW action. Do not assume VPN support or end-to-end protection. Keep deployment decisions with the human reviewer.
