# Consulting Automation

Reusable consulting workflows live here. Each entry links to its executable package, a synthetic case and acceptance criteria.

| Workflow | Package | Example | Checks |
|---|---|---|---|
| Prepare a cryptographic inventory interview | [Bob skill](../../.bob/skills/quantum-safe-discovery/README.md) | [Synthetic state](expected/state.json) | [Conversation checks](acceptance.md) |

## Five-minute demo

Run these commands from the repository root with Python 3.10 or later. The interview utility uses the standard library. For the optional signature test, install the [fixture dependencies](../quantum_safe/ibm/explorer/README.md). Use a new ID if demo already exists.

~~~sh
S=.bob/skills/quantum-safe-discovery/scripts/assessment.py
python3 "$S" init demo --demo
python3 "$S" resume demo
python3 "$S" validate demo
python3 "$S" export demo
cat assessments/demo/summary.md
python3 -m unittest discover -s tests -v
~~~

Compare the report with the [expected output](expected/summary.md). Compare the three assets in qscm-scope.csv with the single API in qse-scope.csv. Only the API has source available for Explorer. The other assets require configuration and vendor reviews. The interview inventory is separate from a scanner-generated cryptography bill of materials (CBOM).

Keep sensitive evidence outside Git in approved storage. Use synthetic examples in commits. Maintain documentation, source, tests, fixtures and commit messages in English.
