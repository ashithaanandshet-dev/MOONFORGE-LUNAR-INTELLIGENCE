# 🌕 MOONFORGE

### AI-Powered Lunar Site Intelligence

**Forging humanity's next home beyond Earth.**

MOONFORGE is an interactive lunar site-selection and analysis platform designed to explore potential landing and habitat locations through multi-criteria decision analysis (MCDA), terrain visualization, configurable mission constraints, and candidate-site comparison.

\<p align="center">   \<a href="[https://moonforge-lunar-intelligence-lyz28ayxrkf4bxatvs3iuh.streamlit.app/](https://moonforge-lunar-intelligence-lyz28ayxrkf4bxatvs3iuh.streamlit.app/)">\<strong>🚀 Launch Live Dashboard\</strong>\</a>   \&nbsp; | \&nbsp;   \<a href="[https://github.com/ashithaanandshet-dev/MOONFORGE-LUNAR-INTELLIGENCE](https://github.com/ashithaanandshet-dev/MOONFORGE-LUNAR-INTELLIGENCE)">\<strong>GitHub Repository\</strong>\</a> \</p>

---

## 🌑 Project Overview

Selecting suitable locations for future lunar missions requires considering multiple environmental and operational factors.

MOONFORGE provides an interactive environment to explore these factors and understand how different criteria influence candidate-site rankings.

The platform brings together:

- Configurable mission constraints.
- Weighted multi-criteria decision analysis.
- Interactive 2D lunar terrain visualization.
- Procedural 3D terrain exploration.
- Candidate-site comparison.
- Explainable scoring contributions.
- Conceptual lunar base-layout visualization.

## ✨ Key Features

| Feature             | Description                                           |
| ------------------- | ----------------------------------------------------- |
| Mission Modes       | EDL and Habitat screening presets                     |
| MCDA Engine         | Configurable weights and relative candidate scoring   |
| Terrain Viewport    | Interactive 2D terrain and screening overlays         |
| Candidate Dossier   | Detailed candidate information and suitability score  |
| Site Comparison     | Compare candidate locations and criteria              |
| 3D Terrain Lab      | Explore procedural lunar terrain                      |
| Base Layout Concept | Visualize a conceptual lunar settlement arrangement   |
| Explainability      | Inspect weighted contributions to candidate scores    |
| CSV Workflow        | Load candidate data using the documented input schema |

## 🛰️ Technology Stack

- **Language:** Python
- **Dashboard:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Visualization:** Plotly
- **Testing:** Pytest
- **Deployment:** Streamlit Community Cloud
- **Version Control:** Git and GitHub

## 🧠 How the Scoring Engine Works

MOONFORGE uses a transparent weighted multi-criteria decision analysis approach.

The scoring engine evaluates four criteria:

1. Sunlight duration — higher values are preferred.
2. Terrain slope — lower values are preferred.
3. Ice-evidence indicator — higher values are preferred.
4. Hazard clearance — greater clearance is preferred.

The overall score is calculated using:

[
S = w_1S_1+w_2S_2+w_3S_3+w_4S_4
]

Where:

- (S) is the overall relative suitability score.
- (S_i) represents the normalized criterion score.
- (w_i) represents the normalized criterion weight.

Weights are automatically normalized so their relative contributions sum to 100%.

The resulting score is a relative comparison within the supplied candidate dataset, not a probability of mission success.

## 🏗️ Project Architecture

```text
MOONFORGE/
│
├── app.py
│
├── luna_site/
│   ├── __init__.py
│   └── scoring.py
│
├── data/
│   ├── sample_candidate_sites.csv
│   ├── README.md
│   └── raw/
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── SCIENTIFIC_SCOPE.md
│   └── screenshots/
│
├── tests/
│   └── test_scoring.py
│
├── requirements.txt
├── CITATION.cff
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## ⚙️ Installation and Setup

### Requirements

- Python 3.10 or newer
- Git
- Modern web browser

### Windows

```powershell
git clone https://github.com/ashithaanandshet-dev/MOONFORGE-LUNAR-INTELLIGENCE.git

cd MOONFORGE-LUNAR-INTELLIGENCE

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

python -m streamlit run app.py
```

### macOS / Linux

```bash
git clone https://github.com/ashithaanandshet-dev/MOONFORGE-LUNAR-INTELLIGENCE.git

cd MOONFORGE-LUNAR-INTELLIGENCE

python3 -m venv .venv

source .venv/bin/activate

python -m pip install -r requirements.txt

python -m streamlit run app.py
```

Open the local address displayed by Streamlit, normally:

`http://localhost:8501`

### Run Tests

```bash
python -m pytest -q
```

## 📊 Dataset Information

The bundled candidate-site dataset is synthetic demonstration data.

The expected CSV fields are:

`site_name, latitude_deg, longitude_deg, sunlight_hours_per_day, slope_deg, ice_evidence_score, hazard_clearance_km`

For details about units, field definitions, and research data requirements, see [`data/README.md`](data/README.md).

## ⚠️ Scientific Scope and Limitations

MOONFORGE is an educational and research-oriented prototype.

The bundled candidate records, procedural terrain, terrain layers, illumination controls, and telemetry are synthetic or illustrative.

They are not validated NASA measurements, LOLA elevation products, physically validated lunar illumination simulations, or engineering assessments.

The MCDA score is a relative screening result and must not be interpreted as a certified landing-site ranking or mission-success probability.

Before using real lunar datasets, coordinate systems, spatial resolution, observation times, uncertainty, processing methods, and source citations must be documented.

Read [`docs/SCIENTIFIC_SCOPE.md`](docs/SCIENTIFIC_SCOPE.md) before interpreting or extending the platform.

## 🔬 Future Research Directions

- Integration of authoritative lunar elevation datasets.
- Real lunar illumination and shadow analysis.
- Improved slope and terrain roughness estimation.
- Traceable remote-sensing resource evidence layers.
- Uncertainty propagation and sensitivity analysis.
- Independent validation using published lunar research.
- More detailed landing and habitat engineering constraints.

## 📚 References and Data Resources

- [NASA Planetary Data System](https://pds.nasa.gov/)
- [NASA Lunar Reconnaissance Orbiter](https://science.nasa.gov/mission/lro/)
- [NASA Moon Trek](https://trek.nasa.gov/moon/)

## 👨‍🚀 Project

**MOONFORGE — AI-Powered Lunar Site Intelligence**

Developed as an aerospace-oriented AI and data-analysis project exploring future lunar landing and habitat-site selection.

**Developer:** Punith Kumar B S

**Live Demo:** [https://moonforge-lunar-intelligence-lyz28ayxrkf4bxatvs3iuh.streamlit.app/](https://moonforge-lunar-intelligence-lyz28ayxrkf4bxatvs3iuh.streamlit.app/)

**Repository:** [https://github.com/ashithaanandshet-dev/MOONFORGE-LUNAR-INTELLIGENCE](https://github.com/ashithaanandshet-dev/MOONFORGE-LUNAR-INTELLIGENCE)

---

*Forging humanity's next home beyond Earth. 🌕*
