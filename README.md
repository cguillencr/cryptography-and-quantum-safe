# IBM Quantum Safe Lab

An independent field guide to post-quantum cryptography (PQC) consulting. Follow a fictional API, an external identity provider and a managed VPN from the first interview to a proposed review plan. No quantum hardware is required.

| Start here | Outcome |
|---|---|
| [Phase 1 with QSCM](docs/qscm.md) | Run a kickoff, plan the environment and select a pilot |
| [Quantum Safe Proxy](docs/proxy.md) | Evaluate interoperability and residual exposure |
| [IBM Quantum offerings](docs/products.md) | Choose an access plan, software package or service |
| [Eight-week learning plan](docs/plan.md) | Prepare and defend a migration proposal |
| [IBM inventory checklist](.bob/skills/quantum-safe-discovery/references/source-map.md) | Map asset categories to interview questions |
| [Asset and library assessment](docs/assessment.md) | Reconcile components, evidence and owners |
| [Bob skill](.bob/skills/quantum-safe-discovery/README.md) | Run an interview and export its scope |
| [Explorer on macOS](docs/explorer.md) | Review a Python signature verifier locally |

## Inventory baseline

Start with [IBM Redbooks, *Transitioning to Quantum-Safe Cryptography on IBM Z*, chapter 2](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=36). The inventory overview identifies what to examine. [Table 2-3](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=37) suggests what to ask. This project extends that IBM Z guidance to hybrid environments.

## Five-minute demo

Run these commands from the repository root with Python 3.10 or later. The interview utility uses the standard library. For the optional signature test, install the [fixture dependencies](docs/explorer.md). Use a new ID if demo already exists.

~~~sh
S=.bob/skills/quantum-safe-discovery/scripts/assessment.py
python3 "$S" init demo --demo
python3 "$S" resume demo
python3 "$S" validate demo
python3 "$S" export demo
cat assessments/demo/summary.md
python3 -m unittest discover -s tests -v
~~~

Compare the report with the [expected output](fixtures/expected/summary.md). Compare the three assets in qscm-scope.csv with the single API in qse-scope.csv. Only the API has source available for Explorer. The other assets require configuration and vendor reviews. The interview inventory is separate from a scanner-generated cryptography bill of materials (CBOM).

Keep sensitive evidence outside Git in approved storage. Use synthetic examples in commits. Maintain documentation, source, tests, fixtures and commit messages in English.
