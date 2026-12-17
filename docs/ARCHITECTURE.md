# Architecture

## High-level design

MOONFORGE is a compact Streamlit application. The interface and visualization logic live in `app.py`; the reusable candidate validation and ranking logic lives in `luna_site/scoring.py`; example records and schema guidance live in `data/`; automated tests live in `tests/`.

```text
Browser
  │
  ▼
Streamlit UI (app.py)
  ├── Mission controls and session state
  ├── Candidate dossier and comparison views
  ├── 2.5D procedural terrain viewport
  ├── 3D procedural terrain explorer (Plotly)
  └── Conceptual base-layout visualization
  │
  ▼
Scoring module (luna_site/scoring.py)
  ├── Required-column and numeric validation
  ├── Min–max criterion normalization
  ├── Weight normalization
  └── Weighted MCDA score and ranking
  │
  ▼
Input data (data/sample_candidate_sites.csv)
  └── Synthetic illustrative candidate records
```

## Runtime flow

1. Streamlit loads the sample CSV relative to the project directory.
2. The app attaches additional explicitly illustrative telemetry used by the dashboard.
3. Mission-mode controls establish default weights; sliders let the user change weights and screening assumptions.
4. `rank_sites()` validates candidate fields, normalizes the four scoring criteria, and returns component scores and ranks.
5. The app applies its additional prototype screening penalties and updates the candidate dossier, comparison views, and weighted-contribution chart.
6. The 2.5D and 3D terrain visualizations are generated procedurally for interface demonstration. They are not used as measured DEM inputs to the scoring engine.

## Main dependencies

- **Streamlit:** interactive application framework.
- **Pandas:** tabular candidate data and ranking results.
- **NumPy:** numerical arrays and procedural terrain generation.
- **Plotly:** interactive charts and 3D surface visualization.
- **Pytest:** automated tests for the scoring module.

## Design boundaries

The current project is a single-process educational prototype. It does not include a database, authentication, a trained machine-learning model, a remote-sensing ingestion pipeline, a physical illumination solver, or a validated mission-planning backend. These should be treated as future extensions, not existing capabilities.
