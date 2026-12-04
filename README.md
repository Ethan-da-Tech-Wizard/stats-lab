# Stats Lab — Dice and Sports Data

[![CI](https://github.com/Ethan-da-Tech-Wizard/stats-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/Ethan-da-Tech-Wizard/stats-lab/actions/workflows/ci.yml)
![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Node 22+](https://img.shields.io/badge/Node.js-22%2B-339933?logo=nodedotjs&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Compact probability and data-engineering exercises combining a casino-standard **Craps Monte Carlo state-machine simulator** in Python with a zero-dependency **MLB SQLite ETL pipeline** in Node.js.

**Status:** Verified learning and data-analysis exercises  
**Built with:** Python 3.9+, Node.js 22+ (`node:sqlite`), CSV, SQLite

[Project guide](docs/PROJECT_GUIDE.md) · [Every file explained](docs/FILE_GUIDE.md) · [Licenses and dependencies](docs/LICENSE_REVIEW.md)

## Overview

- **[craps_simulation.py](craps_simulation.py)** — Models a Pass Line Craps state machine in Python, tracking transitions from the Come-Out roll (instant Natural wins on 7/11, Craps losses on 2/3/12, or Point establishment on 4/5/6/8/9/10) through the Point phase until hitting the point or sevening out. Exposes a deterministic `simulate_craps_game(roller=..., interactive=...)` engine for unit testing and Monte Carlo runs alongside an interactive CLI.
- **[etl.js](etl.js)** — Standalone Node.js (`>= 22.5`) ETL pipeline that fetches MLB match telemetry over HTTPS with Bearer authentication, archives the untouched JSON payload (`raw_matches.json`), normalizes nested records into flat tabular rows with derived totals and winner fields (`cleaned_matches.csv`), and reloads the `mlb_matches` table in `stats.db` via Node's built-in `node:sqlite`.
- **[raw_matches.json](raw_matches.json)** — Sample raw API snapshot (`data`, `meta`, `error`) preserved for offline schema and integrity verification.

[Detailed setup, usage, and development notes](PROJECT_NOTES.md) preserve the previous project documentation.

## 30-Second Quickstart & Verification

Run the Craps simulator and the full unit + data-integrity test suite with zero external packages:

```bash
# Run one round of the Craps state-machine simulator
python3 craps_simulation.py

# Run all unit tests and offline data-integrity checks (9 tests)
python3 -m unittest discover -s tests -v

# Syntax-check the Node.js MLB ETL pipeline
node --check etl.js
```

Captured terminal output from `python3 craps_simulation.py < /dev/null`:

```text
You rolled a 2 and a 3 for a total of 5
Your point is 5
You rolled a 4 and a 2 for a total of 6
You rolled a 3 and a 3 for a total of 6
You rolled a 6 and a 4 for a total of 10
You rolled a 6 and a 6 for a total of 12
You rolled a 3 and a 4 for a total of 7
You rolled a 7! You lose on roll number 6.
```

## Sports-data credentials

The ETL reads `BIGBALLS_API_KEY` from the environment. Copy [`.env.example`](.env.example) to `.env` and add a new key locally; `.env` and `.env.*` are ignored by Git. For a Node version supporting `--env-file`, start it with `node --env-file=.env etl.js`. Never commit a real key, including in the example file.

The ETL contacts an external service and writes local files and a SQLite database. Review the script before running; it drops and recreates a table. If a key was previously published, revoke or rotate it with the provider—Git history can retain old values.

## Repository Layout

| Path | Role |
| --- | --- |
| [craps_simulation.py](craps_simulation.py) | Casino Pass Line Craps state-machine simulator (CLI + programmatic Monte Carlo engine). |
| [etl.js](etl.js) | Zero-dependency Node.js 22+ MLB match ETL pipeline (HTTPS JSON -> CSV + `node:sqlite`). |
| [tests/](tests/) | Automated `unittest` suite covering Craps state transitions (`test_craps.py`) and JSON/SQLite data integrity (`test_data_integrity.py`). |
| [docs/](docs/) | Project guide, file catalog, license review, and dependency inventory. |
| [cleaned_matches.csv](cleaned_matches.csv) | Normalized tabular MLB match output produced by the ETL transform stage. |
| [stats.db](stats.db) | Embedded SQLite database snapshot containing the `mlb_matches` relational table. |
| [raw_matches.json](raw_matches.json) | Raw JSON API extract snapshot retained for auditability and offline tests. |
| [.github/workflows/ci.yml](.github/workflows/ci.yml) | Least-privilege GitHub Actions CI verifying Python compilation, `unittest` suite, and Node.js syntax. |

## Scope and current limits

Sports data retains its original provider rights.

## License

Original project code retains **MIT** terms in [LICENSE](LICENSE). Third-party libraries, media, data, models, and tools retain their own terms. See the [license review](docs/LICENSE_REVIEW.md) and [dependency inventory](docs/DEPENDENCIES.csv).
