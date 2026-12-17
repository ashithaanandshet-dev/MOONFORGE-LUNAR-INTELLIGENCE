# 🌕 MOONFORGE

### Lunar Landing & Habitat Site-Selection Mission Console

An interactive educational prototype for exploring lunar landing and habitat-site screening through transparent multi-criteria decision analysis (MCDA), synthetic terrain visualization, and candidate-site comparison.

> **Important — research integrity:** The bundled candidate records, procedural terrain, terrain layers, illumination controls, and telemetry are synthetic or illustrative demonstration inputs. They are not NASA measurements, LOLA elevation products, validated lunar ephemerides, or engineering assessments. This project is not a landing-safety tool and must not be used for operational mission decisions.

---

## Mission console

MOONFORGE combines a Streamlit dashboard with a transparent scoring module. The interface is organized around mission constraints, a terrain viewport, and a candidate-site dossier.

### Main capabilities

- **Mission modes:** EDL and Habitat screening presets.
- **Configurable MCDA:** adjust criterion weights and screening constraints.
- **Candidate dossier:** inspect the selected candidate's relative score and illustrative telemetry.
- **2.5D terrain viewport:** inspect a synthetic crater field with selectable screening overlays.
- **Lunar-cycle control:** explore illustrative illumination and Earth-visibility values over a notional cycle.
- **Candidate comparison:** review a comparison matrix and scatter plot.
- **Conceptual base layout:** view schematic placement of habitat modules, landing pad, and solar-array tower.
- **3D Terrain Lab:** rotate and zoom a procedural crater surface; adjust simulated Sun azimuth/elevation and vertical exaggeration; switch between elevation, simulated illumination, slope/roughness, and suitability visualization layers.
- **Explainability:** inspect weighted MCDA contributions. These are not SHAP values and do not come from a trained ML model.
- **CSV workflow:** use the bundled example dataset and review the documented input schema.

## Preview

Screenshots can be added to `docs/screenshots/` and embedded here when clean, presentation-ready captures are available. Capture the dashboard at a readable browser zoom with notifications and unrelated windows hidden.

## Quick start

### Requirements

- Python 3.10 or newer
- Windows, macOS, or Linux
- A modern browser

### Windows PowerShell

```powershell
# Open a terminal in the repository root (the folder containing app.py)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit prints a local address, normally `http://localhost:8501`.

### Run the tests

From the repository root:

```bash
python -m pytest -q
```

## How the scoring works

The scoring engine in [`luna_site/scoring.py`](luna_site/scoring.py) validates required fields and numeric ranges, min–max normalizes each criterion to a 0–100 scale, normalizes user-provided weights to sum to one, and computes a weighted sum.

\[
S = w_{sun}S_{sun} + w_{slope}S_{slope} + w_{ice}S_{ice} + w_{hazard}S_{hazard}
\]

- Higher sunlight duration is preferred.
- Lower slope is preferred.
- Higher user-defined ice-evidence indicator is preferred.
- Greater hazard clearance is preferred.

The normalization is relative to the rows in the supplied candidate dataset. Consequently, a candidate's score can change when the comparison set changes. If a criterion has the same value for every candidate, it receives a neutral score of 50. Dashboard screening penalties are additional user-configurable prototype assumptions; they are not certified engineering thresholds.

## Input data

See [`data/README.md`](data/README.md) for the CSV schema. Required columns:

`site_name, latitude_deg, longitude_deg, sunlight_hours_per_day, slope_deg, ice_evidence_score, hazard_clearance_km`

The bundled [`data/sample_candidate_sites.csv`](data/sample_candidate_sites.csv) is synthetic. If you supply another dataset, document its source, units, coordinate reference system, spatial resolution, observation time, processing steps, and uncertainty. Do not treat a column named `ice_evidence_score` as a physical ice concentration or confirmed resource estimate unless it has a defensible definition and traceable source.

## Repository map

```text
LUNA-SITE-AI/
├── app.py                       # Streamlit mission-console interface
├── luna_site/
│   ├── __init__.py
│   └── scoring.py                # Validation, normalization, weighted MCDA
├── data/
│   ├── sample_candidate_sites.csv # Synthetic demonstration candidates
│   ├── README.md                 # Input schema and data guidance
│   └── raw/                      # Reserved for local raw data (ignored by Git)
├── tests/
│   └── test_scoring.py           # Scoring-engine tests
├── docs/
│   ├── ARCHITECTURE.md
│   └── SCIENTIFIC_SCOPE.md
├── requirements.txt
├── CONTRIBUTING.md
├── CITATION.cff
├── LICENSE
└── README.md
```

## Scientific scope and limitations

The 3D terrain is generated procedurally in code. Its relief, candidate markers, illumination proxy, roughness layer, and suitability visualization are synthetic. The Sun controls change a visualization input; they do not calculate validated solar ephemerides or physically ray-traced lunar shadows. The 3D terrain suitability layer is a visual demonstration and is not the same as the candidate ranking score.

The dashboard's thermal range, regolith depth, Earth visibility, and related telemetry are illustrative placeholders. The MCDA output is a relative screening score over the supplied candidate set, not a probability of mission success or a certified landing-site ranking.

Read [`docs/SCIENTIFIC_SCOPE.md`](docs/SCIENTIFIC_SCOPE.md) before interpreting outputs or extending the project with external data.

## Research roadmap

1. Ingest traceable lunar datasets from authoritative archives and preserve product identifiers and citations.
2. Select and document coordinate reference systems; implement reprojection and spatial alignment.
3. Derive slope and roughness from a suitable lunar DEM with documented pixel scale and uncertainty.
4. Implement time-dependent illumination analysis using validated geometry and ephemeris inputs.
5. Define remote-sensing evidence layers precisely; avoid treating proxy scores as measured resource abundance.
6. Add uncertainty propagation, sensitivity analysis, and independent validation against published sources.
7. Add domain-reviewed landing constraints before making any engineering claims.

Potential starting points:

- [NASA Planetary Data System](https://pds.nasa.gov/)
- [NASA Lunar Reconnaissance Orbiter](https://science.nasa.gov/mission/lro/)
- [NASA Moon Trek](https://trek.nasa.gov/moon/)

## GitHub setup

1. Create a **public** repository named `LUNA-SITE-AI` (or your preferred name) on GitHub.
2. Extract this project ZIP and open the inner `LUNA-SITE-AI` folder in VS Code.
3. Review the files and make sure no `.venv`, secrets, private data, or unrelated files are included.
4. In the VS Code terminal, run:

```bash
git init
git add .
git commit -m "Initial release: MOONFORGE lunar intelligence console"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/LUNA-SITE-AI.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use the repository URL GitHub gives you. If Git asks you to authenticate, complete the browser sign-in prompt.

## License

See [`LICENSE`](LICENSE).

## Mission Control 6.0 interface improvements

- Improved Plotly colorbar placement and reduced unused modebar controls.
- Replaced the compact radial gauge with a readable suitability progress indicator.
- Shortened telemetry labels and retained precise values in metric tooltips.
- Added live weight-total feedback; MCDA weights are normalized automatically during scoring.
- Added a one-click reset for mission weights and screening constraints.
- Cached candidate ranking and procedural terrain geometry to reduce repeated computation.
- The candidate selector remains the shared source of truth for the 2D viewport, dossier, and 3D terrain markers.

The secondary analysis views remain grouped in Streamlit tabs. All terrain, illumination, telemetry, and candidate records remain illustrative synthetic demo data unless explicitly identified otherwise.
