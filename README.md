# Winter Academy 2026 · Data Quality

Materials for the **Data Quality** session at the Dataroots Winter Academy 2026.

> **Instructor:** Eya Akrimi · Data Management Engineer @ Dataroots
> **When:** Wed 16 Dec 2026
> **Format:** theory in the morning, then ~50 min hands-on with [Soda Core](https://www.soda.io/)

---

## Setup (5 minutes)

You need **git** and either **[uv](https://docs.astral.sh/uv/)** (recommended) or **Python 3.10, 3.11 or 3.12**.

> ⚠ Python 3.13+ is not supported by Soda Core 3.x (its DuckDB plugin pins
> DuckDB 1.0, which has no wheels for 3.13). With `uv` this doesn't matter:
> it reads `.python-version` and downloads Python 3.12 for you.

```bash
# 1. Clone
git clone https://github.com/datarootsio/winteracademy-2026-data-quality.git
cd winteracademy-2026-data-quality

# 2. Install (choose one)
uv sync && source .venv/bin/activate          # ← fast, recommended
# or, with Python 3.10–3.12 already installed:
python -m venv .venv && source .venv/bin/activate && pip install -e .

# 3. Generate the dirty dataset
python data/generate_dirty_data.py

# 4. First scan: should show 1 PASS and 4 FAIL (that's the point)
soda scan -d avocados -c soda/configuration.yml soda/checks_starter.yml
```

If the last command prints a scan summary, **you're ready**.

On Windows, activate with `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

### Optional: switch off Soda's usage telemetry

Soda Core sends anonymous usage stats by default. On restricted networks this
prints a long proxy traceback after the scan (the scan itself still works).
To switch it off:

```bash
mkdir -p ~/.soda && echo "send_anonymous_usage_stats: false" > ~/.soda/config.yml
```

### Troubleshooting

| Symptom | Fix |
| --- | --- |
| `uv sync` starts compiling DuckDB (takes ages) | You're on Python 3.13+. Use `uv sync` with the repo's `.python-version`, or create the venv with 3.12: `uv venv -p 3.12` |
| `No module named 'distutils'` | Your env is missing `setuptools`. Run `pip install "setuptools<81"` |
| `soda: command not found` | The venv isn't active. `source .venv/bin/activate`, or prefix with `uv run soda ...` |
| Freshness check fails | You generated the data on another day. Run `python data/generate_dirty_data.py` again |

---

## Agenda

| Block | Duration |
| --- | --- |
| Intro, agenda, knowledge check | 15 min |
| 01 · **Why data quality** | 20 min |
| 02 · **What is DQ + the 6 dimensions** | 25 min |
| 03 · **Profiling** | 15 min |
| ☕ **Break** | 15 min |
| 04 · **Where DQ lives in a pipeline** (shift-left) | 20 min |
| 05 · **Tool landscape** (Soda, GX, dbt tests, …) | 10 min |
| 06 · **Hands-on with Soda** 🛠️ | 50 min |
| 07 · **Wrap-up & Q&A** | 10 min |

---

## Repo layout

```
.
├── README.md
├── pyproject.toml                ← deps: soda-core-duckdb, pandas, jupyter, ydata-profiling
├── .python-version               ← 3.12 (uv picks this up)
├── data/
│   ├── generate_dirty_data.py    ← creates avocados.duckdb with realistic dirt
│   └── inject_incident.py        ← exercise 3: break a copy of the clean table
├── soda/
│   ├── configuration.yml         ← the DuckDB data source
│   ├── checks_starter.yml        ← the 5 checks we run first
│   └── checks_extended.yml       ← schema, valid values, ranges, freshness, owners
├── exercises/
│   ├── 01_first_scan.md
│   ├── 02_add_your_checks.md
│   ├── 03_break_it_on_purpose.md
│   └── notebook.ipynb            ← optional Jupyter path
├── solutions/                    ← DO NOT PEEK 👀
│   ├── SOLUTIONS.md
│   ├── checks_solution.yml       ← exercise 2
│   ├── checks_today_schema.yml   ← exercise 3, step 1 (schema gate)
│   └── checks_today.yml          ← exercise 3, step 2 (content checks)
├── slides/
│   └── DataQuality-WA2026.pptx
└── .github/workflows/
    └── soda-ci.yml               ← DQ in CI (bonus discussion at the end)
```

---

## About Soda in one paragraph

**Soda Core** is an open-source data quality framework. You write human-readable
checks in YAML (`SodaCL`), things like *"no missing values in `region`"* or
*"row count > 0"*, and `soda scan` runs them against a database. It supports
DuckDB, PostgreSQL, Snowflake, BigQuery, Databricks and more. **Soda Cloud** is
the paid sibling: a UI, scheduling, notifications and catalog integrations on
top of the same checks.

This repo uses **Soda Core 3.x and SodaCL**. Soda 4.x moved to a different,
contract-based YAML format; the ideas carry over, the syntax doesn't.

---

## Credits & prior art

First run at Roots Academy 2026 (September). Builds on earlier Dataroots
academy data-quality sessions (2023 Great Expectations by the KBC team; 2024
Data Quality). The hands-on runs on Soda + DuckDB so nobody needs cloud
credentials.

## License

MIT, see [LICENSE](./LICENSE).
