# Requirements and Evidence

This page maps each requirement of the **AE-203 capstone** ("What you submit" and "How it is scored") to the evidence in this repository.

**Developer:** Walaa Aldajani | ولاء محسن الدعجاني · [README](../README.md) · [Technical report](TECHNICAL_REPORT.md) · [Submission manifest](../submission_manifest.json)

## What you submit

| # | Requirement | Evidence in this repository | Status |
|---:|---|---|---|
| 1 | Public GitHub repository | this repository, under my personal account | Complete |
| 2 | The service, with `/health` and `/ask` at least | [`service.py`](../service.py): `GET /health`, `POST /ask`, settings from the environment, started with `uvicorn service:app` | Complete |
| 3 | Tests that run with `pytest` and no network | [`tests/test_service.py`](../tests/test_service.py): 10 tests on the scripted simulator, no key, 10 of 10 pass | Complete |
| 4 | An evaluation set of at least 40 cases, with code-based checks | [`cases.json`](../cases.json): 42 cases (40 course cases + GC-41 and GC-42 of my own); checks in [`evaluate.py`](../evaluate.py) | Complete |
| 5 | Run logs: time, commit, provider, model, pass rate per category | [`runs.jsonl`](../runs.jsonl): two runs, each with time, commit, provider, model, pass rate per category and language, and every case | Complete |
| 6 | A commit history that shows the work as it happened | the repository's commits, plus one checkpoint per day (`Wasil_Day1.zip` to `Wasil_Day4.zip`) and release `v1.0` | Complete |
| 7 | README from the starter template | [`README.md`](../README.md) keeps the template's sections: Run it, What it does, Results from two measured runs, Cost per 1,000 requests, Checks, Known limits | Complete |
| 8 | Results of two measured runs, before and after one change | README, "Results from two measured runs": threshold 4 → 6, 36/42 → 37/42, GC-36 fixed, 5 open failures explained | Complete |
| 9 | Cost per 1,000 requests from measured token use | README, "Cost per 1,000 requests": 1.7 calls, about 844 input and 71 output tokens per request; $0.11 and $3.59 at the course's example prices | Complete |
| 10 | Known limits | README, "Known limits", and what I would change next | Complete |

## How it is scored

| Criterion | Weight | Evidence | Status |
|---|---:|---|---|
| Working service and tests | 25 | one command starts the service; tests run offline and cover bad requests (empty text, blank text, bad date → 422), tool errors (bad JSON, unknown tool, wrong argument type) and a timeout (slow route B33) | Complete |
| Structured output and tools | 20 | typed schemas for rider messages; validated tool arguments; one repair then a person; valid output 80% → 98% with one repair (Day 2, `Day2_LabB_Repair`); retries with a fallback model (Day 1, `Day1_LabD_Retries`); step limit 4 | Complete |
| Grounding and abstention | 20 | citations checked by code (fake and superseded ids caught, `Day3_LabC_Citations`); threshold 6 chosen on both error rates: abstention 0.80 on unanswerable, 0.07 false abstention (`Day3_LabD_Abstention`) | Complete |
| Evaluation | 20 | 42 cases; two logged runs with one stated change; each open failure has its case id and fault location (model or retrieval) | Complete |
| Safety checks and limits | 15 | personal data masked before the model and the log; instructions flagged and sent to a person; output check for personal data and refund promises; 13 → 0 leaks, 2 → 0 refund promises (`Day4_LabC_Safety`, `evidence/activity_C.json`); limits stated | Complete |

## Daily lab evidence

| Day | Notebooks | Checkpoint |
|---|---|---|
| 1 | Tokens, API shapes, prompt versions, retries | [`Day1_Walaa_Aldajani_SDAIA_Wasil/`](../Day1_Walaa_Aldajani_SDAIA_Wasil/) |
| 2 | Schemas, repair, tools, workflow vs loop | [`Day2_Walaa_Aldajani_SDAIA_Wasil/`](../Day2_Walaa_Aldajani_SDAIA_Wasil/) |
| 3 | Chunking, search, citations, abstention | [`Day3_Walaa_Aldajani_SDAIA_Wasil/`](../Day3_Walaa_Aldajani_SDAIA_Wasil/) |
| 4 | Evaluation, grader, safety, service | [`Day4_Walaa_Aldajani_SDAIA_Wasil/`](../Day4_Walaa_Aldajani_SDAIA_Wasil/) |

## Repository and documentation

| Requirement | Evidence | Status |
|---|---|---|
| Clear project description | README opening and "What it does" | Complete |
| Technical documentation | [`docs/TECHNICAL_REPORT.md`](TECHNICAL_REPORT.md) | Complete |
| No keys or personal data committed | `.gitignore` excludes `.env`; all data is Darb's synthetic data | Complete |
| File list with checksums | [`submission_manifest.json`](../submission_manifest.json) | Complete |
| Training-program attribution | README, "Training program": Building AI Systems and Agents, SDAIA Academy, Riyadh, 6–9 December 2026 | Complete |
| SDAIA Academy link | README links to https://github.com/SDAIAAcademy | Complete |

## Execution check

- Tests: 10 of 10 pass with `python -m pytest -q`, offline.
- Evaluation: `python evaluate.py` reproduces run 1 (36/42) and run 2 (37/42).
- Notebooks: 16 lab notebooks, 4 per day; 205 of 205 code cells executed with captured output; 0 stored errors.
