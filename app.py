import math
from pathlib import Path
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st
from luna_site.scoring import rank_sites

st.set_page_config(page_title="MOONFORGE | Lunar Intelligence Console", page_icon="🌕", layout="wide", initial_sidebar_state="collapsed")

# ---------- Visual system ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root { --bg:#070b13; --panel:#0d1421; --panel2:#101b2b; --line:#1e3045; --muted:#8da2b8; --cyan:#63e6e2; --lime:#b7f36b; --amber:#ffc66d; --red:#ff6b78; }
html, body, [data-testid="stAppViewContainer"] { background:radial-gradient(ellipse at 48% -15%, #17304a 0%, #0a1220 40%, #070b13 78%); color:#e9f1fb; font-family:'Space Grotesk',sans-serif; }
[data-testid="stHeader"] { background:transparent; }
.block-container { padding:1.0rem 1.5rem 2rem; max-width:1800px; }
h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; letter-spacing:-.035em; }
h1 { font-size:1.7rem !important; }
p, label, div { }
[data-testid="stMetric"] { background:linear-gradient(145deg,#111e2d,#0c1420); border:1px solid var(--line); border-radius:13px; padding:10px 11px; min-width:0; overflow:visible; }
[data-testid="stMetricLabel"] { color:var(--muted) !important; font-size:.72rem !important; text-transform:uppercase; letter-spacing:.1em; }
[data-testid="stMetricValue"] { color:#f2f7ff !important; font-family:'DM Mono',monospace; font-size:clamp(.88rem,1.15vw,1.22rem) !important; white-space:normal !important; overflow-wrap:anywhere; }
[data-testid="stMetricLabel"] { white-space:normal !important; overflow-wrap:anywhere; }
[data-testid="stMetricDelta"] { white-space:normal !important; }
[data-testid="stVerticalBlockBorderWrapper"] { border-color:var(--line) !important; background:rgba(12,20,32,.82); border-radius:15px; }
div[data-testid="stSelectbox"] > label, div[data-testid="stSlider"] > label { color:#a9bed1; font-size:.78rem; }
.stButton>button, .stDownloadButton>button { border:1px solid #2c5369; border-radius:9px; background:linear-gradient(110deg,#15364a,#142b3b); color:#dffdfb; font-weight:600; }
.stButton>button:hover { border-color:var(--cyan); color:white; box-shadow:0 0 18px #63e6e233; }
div[data-testid="stTabs"] button { color:#91a9bf; }
div[data-testid="stTabs"] button[aria-selected="true"] { color:var(--cyan); border-bottom-color:var(--cyan); }
section[data-testid="stSidebar"] { background:#09111d; border-right:1px solid var(--line); }
hr { border-color:var(--line); }
.missionbar { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:12px 16px; background:linear-gradient(90deg,#101d2c,#0b1421); border:1px solid #24384e; border-radius:14px; margin-bottom:14px; box-shadow:0 8px 28px #0005; }
.brand { font-size:1.03rem; font-weight:700; letter-spacing:.11em; color:#eaf7ff; }
.brand span { color:var(--cyan); }
.kicker { color:#7892aa; font: .67rem 'DM Mono',monospace; letter-spacing:.14em; text-transform:uppercase; }
.status { color:#b7f36b; font: .69rem 'DM Mono',monospace; border:1px solid #45623d; background:#172719; padding:5px 9px; border-radius:20px; }
.panel-title { color:#b6c9da; font: .72rem 'DM Mono',monospace; text-transform:uppercase; letter-spacing:.13em; margin:0 0 8px; }
.data-tag { display:inline-block; color:#9eb5c9; background:#122236; border:1px solid #253e56; border-radius:5px; padding:3px 7px; margin:2px; font: .63rem 'DM Mono',monospace; }
.score-big { font: 2.1rem 'DM Mono',monospace; color:var(--lime); }
.rationale { background:linear-gradient(120deg,#122d32,#10202b); border:1px solid #28545a; border-left:3px solid var(--cyan); padding:12px; border-radius:10px; color:#d6e9ed; font-size:.86rem; line-height:1.5; }
.smallnote { color:#8299ad; font-size:.72rem; line-height:1.45; }
.pulse { width:8px;height:8px;border-radius:50%;background:#b7f36b;display:inline-block;box-shadow:0 0 0 0 #b7f36b99;animation:pulse 1.8s infinite; }
@keyframes pulse { 0%{box-shadow:0 0 0 0 #b7f36b88} 70%{box-shadow:0 0 0 9px #b7f36b00} 100%{box-shadow:0 0 0 0 #b7f36b00} }
div[data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"] { background:#63e6e2; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="missionbar">
 <div><div class="brand">◉ MOON<span>—</span>FORGE</div><div class="kicker">Lunar surface mission planning console · prototype 0.2</div></div>
 <div style="text-align:right"><div class="status"><span class="pulse"></span> ANALYSIS ENGINE ONLINE</div><div class="kicker" style="margin-top:6px">SIMULATION DATASET · NOT FLIGHT CERTIFIED</div></div>
</div>
""", unsafe_allow_html=True)

# ---------- Session state ----------
if "selected_site" not in st.session_state: st.session_state.selected_site = "Site Alpha"
if "timeline" not in st.session_state: st.session_state.timeline = 14

WEIGHT_DEFAULTS = {"w_sun": 30, "w_slope": 20, "w_ice": 30, "w_hazard": 20}
EDL_WEIGHT_DEFAULTS = {"w_sun": 10, "w_slope": 35, "w_ice": 10, "w_hazard": 45}
for _key, _value in {**WEIGHT_DEFAULTS, **{"max_slope": 5.0, "hazard_radius": 50, "min_sun": 70, "min_earth": 70, "psr_distance": 3.0}}.items():
    st.session_state.setdefault(_key, _value)

@st.cache_data(show_spinner=False)
def cached_rank_sites(data: pd.DataFrame, weight_items: tuple):
    return rank_sites(data, dict(weight_items))

@st.cache_data(show_spinner=False)
def cached_terrain_geometry(exaggeration: float):
    axis = np.linspace(-5.0, 5.0, 145)
    X, Y = np.meshgrid(axis, axis)
    R = np.sqrt(X**2 + Y**2)
    basin = -1.18 * np.exp(-(R / 2.05)**2)
    rim = 0.62 * np.exp(-((R - 2.55) / 0.27)**2)
    ejecta = 0.095 * np.cos(3.8 * R + 0.35 * np.sin(2*X)) * np.exp(-R / 4.1)
    secondary = (
        -0.34 * np.exp(-(((X-2.05)**2 + (Y+1.25)**2) / 0.24))
        + 0.16 * np.exp(-((np.sqrt((X-2.05)**2 + (Y+1.25)**2)-0.58)**2) / 0.035)
        -0.25 * np.exp(-(((X+2.45)**2 + (Y-1.75)**2) / 0.19))
        + 0.13 * np.exp(-((np.sqrt((X+2.45)**2 + (Y-1.75)**2)-0.48)**2) / 0.03)
        -0.18 * np.exp(-(((X-0.4)**2 + (Y-3.55)**2) / 0.14))
    )
    micro = 0.025 * (np.sin(7.1*X + 1.4*Y) * np.cos(6.3*Y - 0.7*X))
    Z = (basin + rim + ejecta + secondary + micro) * exaggeration
    dz_dy, dz_dx = np.gradient(Z, axis[1]-axis[0], axis[1]-axis[0])
    slope = np.degrees(np.arctan(np.sqrt(dz_dx**2 + dz_dy**2)))
    roughness = np.clip((slope / max(float(np.percentile(slope, 96)), 1)), 0, 1) * 100
    return axis, X, Y, Z, dz_dx, dz_dy, slope, roughness

REGIONS = ["Shackleton Crater Rim", "Malapert Massif", "Connecting Ridge", "Aristarchus Plateau"]
sites_path = Path(__file__).parent / "data" / "sample_candidate_sites.csv"
raw = pd.read_csv(sites_path)
# Enrich the synthetic demo candidates with stable illustrative telemetry for this prototype.
extras = pd.DataFrame({
    "site_name": raw.site_name,
    "illumination_pct": [86, 78, 91, 69, 82, 74],
    "earth_visibility_pct": [94, 88, 82, 96, 79, 90],
    "thermal_range_c": ["-165 to -35", "-172 to -42", "-158 to -31", "-180 to -48", "-169 to -38", "-176 to -44"],
    "regolith_depth_m": [4.2, 3.7, 5.1, 2.9, 4.6, 3.3],
    "comm_blackout_hr": [1.4, 2.8, 3.6, 1.1, 4.2, 2.0],
})
raw = raw.merge(extras, on="site_name")

# ---------- Top mission controls ----------
bar1, bar2, bar3, bar4 = st.columns([1.45, 1.0, 1.35, 1.2])
with bar1:
    region = st.selectbox("TARGET REGION", REGIONS, index=0)
with bar2:
    mode = st.segmented_control("MISSION MODE", ["EDL MODE", "HABITAT MODE"], default="HABITAT MODE")
    if mode is None: mode = "HABITAT MODE"
with bar3:
    st.markdown('<div class="kicker" style="margin-top:8px">ACTIVE DATA LAYERS</div><div><span class="data-tag">DEMO DEM</span><span class="data-tag">ILLUMINATION MODEL</span><span class="data-tag">HAZARD INDEX</span></div>', unsafe_allow_html=True)
with bar4:
    st.markdown('<div class="kicker" style="margin-top:8px">MODEL STATUS</div><div style="color:#ffc66d;font: .77rem DM Mono">RULE-BASED MCDA · NO ML CLAIM</div>', unsafe_allow_html=True)

# ---------- 3-zone workspace ----------
left, center, right = st.columns([0.92, 2.15, 1.12], gap="medium")

with left:
    st.markdown('<div class="panel-title">01 / Mission constraints</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("**Suitability weighting**")
        defaults = EDL_WEIGHT_DEFAULTS if mode == "EDL MODE" else WEIGHT_DEFAULTS
        if st.button("↺ Reset controls", use_container_width=True, help="Restore mission weights and screening constraints to their defaults."):
            for key, value in defaults.items(): st.session_state[key] = value
            for key, value in {"max_slope": 10.0 if mode == "EDL MODE" else 5.0, "hazard_radius": 50, "min_sun": 70, "min_earth": 70, "psr_distance": 3.0}.items(): st.session_state[key] = value
            st.rerun()
        w_sun = st.slider("Solar illumination", 0, 100, key="w_sun", help="Relative importance of illumination; weights are normalized to shares during scoring.")
        w_slope = st.slider("Terrain slope", 0, 100, key="w_slope")
        w_ice = st.slider("Resource proximity", 0, 100, key="w_ice")
        w_hazard = st.slider("Hazard clearance", 0, 100, key="w_hazard")
        weight_total = w_sun + w_slope + w_ice + w_hazard
        st.caption(f"Weight total: **{weight_total} points** · normalized automatically to 100% for scoring.")
        st.progress(min(weight_total / 400, 1.0), text="Relative weighting input (0–400)")
        st.divider()
        max_slope = st.slider("Max preferred slope (°)", 1.0, 15.0, key="max_slope", step=0.5)
        hazard_radius = st.slider("Hazard-free radius (m)", 20, 150, key="hazard_radius", step=5)
        min_sun = st.slider("Min illumination (%)", 20, 100, key="min_sun")
        min_earth = st.slider("Min Earth visibility (%)", 20, 100, key="min_earth")
        psr_distance = st.slider("Resource proximity (km)", 0.5, 10.0, key="psr_distance", step=0.5)
        st.caption("Weights and constraints are user-defined screening assumptions, not certified engineering limits.")

weights = {"sunlight": w_sun, "slope": w_slope, "ice": w_ice, "hazard": w_hazard}
ranked = cached_rank_sites(raw, tuple(weights.items()))
# Transparent hard-constraint penalties, with criterion scores still visible.
ranked["constraint_penalty"] = 0.0
ranked.loc[ranked.slope_deg > max_slope, "constraint_penalty"] += 12
ranked.loc[ranked.illumination_pct < min_sun, "constraint_penalty"] += 8
ranked.loc[ranked.earth_visibility_pct < min_earth, "constraint_penalty"] += 5
ranked["suitability_score"] = (ranked.suitability_score - ranked.constraint_penalty).clip(0,100).round(1)
ranked = ranked.sort_values("suitability_score", ascending=False).reset_index(drop=True)
ranked["rank"] = np.arange(1, len(ranked)+1)
selected = st.session_state.selected_site
if selected not in ranked.site_name.values: selected = ranked.iloc[0].site_name
chosen = ranked[ranked.site_name == selected].iloc[0]

with center:
    st.markdown('<div class="panel-title">02 / Lunar terrain viewport</div>', unsafe_allow_html=True)
    with st.container(border=True):
        v1, v2, v3 = st.columns([1.1, 1.0, 1.0])
        with v1:
            overlay = st.selectbox("VIEW LAYER", ["Suitability heatmap", "Slope & hazard mask", "Illumination field", "Earth visibility"], label_visibility="collapsed")
        with v2:
            show_zones = st.toggle("Show mission zones", value=True)
        with v3:
            show_labels = st.toggle("Candidate labels", value=True)

        # SVG-based 2.5D terrain viewport.
        # Plotly Surface/Scatter3d require WebGL; some Windows/Chrome GPU setups
        # render a blank panel. This 2D terrain + contour renderer avoids WebGL.
        n = 85
        x = np.linspace(-5, 5, n)
        y = np.linspace(-5, 5, n)
        X, Y = np.meshgrid(x, y)
        R = np.sqrt(X**2 + Y**2)
        Z = (
            -0.42 * np.exp(-((R - 3.0)**2) / 0.22)
            + 0.10 * np.sin(X * 1.4) * np.cos(Y * 1.2)
            + 0.05 * np.cos(R * 2.5)
            + 0.16 * np.exp(-((X + 1.4)**2 + (Y - 1.2)**2) / 1.1)
        )

        if overlay == "Suitability heatmap":
            field = 58 + 22*np.cos((X-1.3)*0.45) - 16*np.exp(-((X+1.8)**2+(Y+1.0)**2)/2.0) + 9*np.sin(Y*.65)
            colorscale = [[0,"#7d2738"],[0.45,"#b77a42"],[0.7,"#8eaa56"],[1,"#b7f36b"]]
            color_title = "Suitability"
        elif overlay == "Slope & hazard mask":
            field = np.clip(30 + 55*np.abs(np.sin(X*.7)*np.cos(Y*.55)),0,100)
            colorscale = [[0,"#b7f36b"],[0.5,"#d6a75c"],[1,"#d94c5b"]]
            color_title = "Hazard index"
        elif overlay == "Illumination field":
            field = np.clip(55 + 35*np.sin(X*.35 + st.session_state.timeline/7)*np.cos(Y*.3),0,100)
            colorscale = "Solar"
            color_title = "Illumination"
        else:
            field = np.clip(65 + 28*np.cos(X*.3-Y*.2),0,100)
            colorscale = "Teal"
            color_title = "Earth visibility"

        fig = go.Figure()
        fig.add_trace(go.Heatmap(
            x=x, y=y, z=field, colorscale=colorscale, zmin=0, zmax=100,
            colorbar=dict(title=dict(text=color_title, side="top", font=dict(color="#9fb4c7", size=10)),
                          tickfont=dict(color="#9fb4c7", size=9), x=1.02, xanchor="left", y=0.48, len=0.78, thickness=12),
            hovertemplate="Local X: %{x:.2f} km<br>Local Y: %{y:.2f} km<br>Index: %{z:.1f}<extra></extra>"
        ))
        fig.add_trace(go.Contour(
            x=x, y=y, z=Z, showscale=False, opacity=0.42,
            contours=dict(coloring="none", showlabels=False, start=-0.4, end=0.25, size=0.05),
            line=dict(color="#d9e7f5", width=0.8),
            hoverinfo="skip", name="Terrain elevation contours"
        ))

        coords = [(-2.4,1.5),(-.8,.3),(1.2,-1.3),(2.6,1.0),(.3,2.7),(-2.0,-2.0)]
        pin_x, pin_y, pin_text, pin_sizes, pin_colors = [], [], [], [], []
        for _, row in ranked.iterrows():
            cx, cy = coords[list(raw.site_name).index(row.site_name)]
            pin_x.append(cx); pin_y.append(cy)
            pin_text.append(row.site_name.replace("Demo ", ""))
            pin_sizes.append(18 if row.site_name == selected else 12)
            pin_colors.append("#b7f36b" if row.site_name == selected else "#63e6e2")
        fig.add_trace(go.Scatter(
            x=pin_x, y=pin_y, mode="markers+text" if show_labels else "markers",
            text=pin_text if show_labels else None, textposition="top center",
            textfont=dict(color="#efffff", size=10),
            marker=dict(size=pin_sizes, color=pin_colors, symbol="diamond",
                        line=dict(color="#efffff", width=1.2)),
            customdata=[[name, float(score)] for name, score in zip(ranked.site_name, ranked.suitability_score)],
            hovertemplate="<b>%{customdata[0]}</b><br>Relative score: %{customdata[1]:.1f}<extra></extra>",
            name="Candidate sites"
        ))

        if show_zones:
            selected_idx = list(raw.site_name).index(selected)
            cx, cy = coords[selected_idx]
            for radius, color, label in [
                (0.35, "#ffc66d", "Habitat zone"),
                (0.65, "#63e6e2", "Operations zone"),
                (1.0, "#ff8b8b", "Landing separation concept"),
            ]:
                theta = np.linspace(0, 2*np.pi, 120)
                fig.add_trace(go.Scatter(
                    x=cx + radius*np.cos(theta), y=cy + radius*np.sin(theta),
                    mode="lines", line=dict(color=color, width=2, dash="dash"),
                    name=label, hoverinfo="skip"
                ))

        fig.update_layout(
            height=520, margin=dict(l=8, r=88, t=24, b=8),
            paper_bgcolor="#0b1420", plot_bgcolor="#0b1420",
            xaxis=dict(title="Local east-west (schematic km)", range=[-5,5],
                       gridcolor="#1e3045", zerolinecolor="#29435a",
                       color="#9fb4c7", scaleanchor="y"),
            yaxis=dict(title="Local north-south (schematic km)", range=[-5,5],
                       gridcolor="#1e3045", zerolinecolor="#29435a",
                       color="#9fb4c7"),
            legend=dict(orientation="h", y=-0.18, font=dict(color="#9fb4c7", size=9)),
            dragmode="pan"
        )
        st.plotly_chart(
            fig, use_container_width=True,
            config={"displayModeBar": True, "modeBarButtonsToRemove": ["lasso2d", "select2d"], "displaylogo": False, "scrollZoom": True, "responsive": True}
        )
        st.markdown(
            '<div class="smallnote">Illustrative 2.5D crater terrain with elevation contours — not a LOLA DEM. '
            'This SVG-compatible view avoids WebGL blank-canvas issues. Candidate pins and zone rings are schematic. '
            'Pan to move; scroll to zoom.</div>',
            unsafe_allow_html=True
        )

        st.caption(f"Active candidate: **{selected}** · selection is shared with the dossier and 3D terrain markers.")
        st.markdown("**Lunar illumination / mission timeline**")
        day = st.slider("Synodic-cycle scrubber (illustrative day)", 0, 29, st.session_state.timeline, key="timeline_slider")
        st.session_state.timeline = day
        illum_now = float(np.clip(chosen.illumination_pct + 12*np.sin((day/29.5)*2*np.pi), 0, 100))
        earth_now = float(np.clip(chosen.earth_visibility_pct + 5*np.cos((day/29.5)*2*np.pi), 0, 100))
        t1,t2,t3 = st.columns(3)
        t1.metric("Light proxy", f"{illum_now:.0f}%", help=f"Illustrative simulated illumination proxy: {illum_now:.2f}%")
        t2.metric("Earth view", f"{earth_now:.0f}%", help=f"Illustrative simulated Earth visibility: {earth_now:.2f}%")
        t3.metric("Cycle day", f"{day}/29.5", help=f"Illustrative lunar-cycle position: day {day} of 29.5")
        st.caption("Timeline values are illustrative periodic animations, not ephemeris calculations or Artemis launch-window predictions.")

with right:
    st.markdown('<div class="panel-title">03 / Candidate dossier</div>', unsafe_allow_html=True)
    with st.container(border=True):
        options = ranked.site_name.tolist()
        picked = st.selectbox("SELECT CANDIDATE", options, index=options.index(selected))
        if picked != st.session_state.selected_site:
            st.session_state.selected_site = picked
            st.rerun()
        chosen = ranked[ranked.site_name == picked].iloc[0]
        st.markdown(f'<div class="kicker">COMPOSITE SITE SUITABILITY</div><div class="score-big">{chosen.suitability_score:.1f}<span style="font-size:.9rem;color:#91a9bf"> / 100</span></div>', unsafe_allow_html=True)
        st.progress(float(chosen.suitability_score) / 100, text=f"Relative suitability · {chosen.suitability_score:.1f} / 100")
        st.caption("Relative ranking score within this synthetic candidate set; not a probability of mission success.")
        rationale = (f"{picked} ranks #{int(chosen['rank'])} in this candidate set. "
                     f"Its illustrative inputs include {chosen.sunlight_hours_per_day:.1f} sunlight hours/day, "
                     f"{chosen.slope_deg:.1f}° slope, an ice-evidence indicator of {chosen.ice_evidence_score:.0f}/100 "
                     f"and {chosen.hazard_clearance_km:.1f} km hazard clearance. "
                     f"These values are synthetic demonstration inputs, not measured lunar telemetry.")
        st.markdown(f'<div class="rationale"><b>◈ Decision rationale</b><br>{rationale}</div>', unsafe_allow_html=True)
        st.divider()
        st.markdown("**Site telemetry · demo inputs**")
        m1,m2 = st.columns(2)
        m1.metric("Slope", f'{chosen.slope_deg:.1f}°')
        m2.metric("Sunlight", f'{chosen.illumination_pct:.0f}%')
        m1.metric("Earth visibility", f'{chosen.earth_visibility_pct:.0f}%')
        m2.metric("Hazard clearance", f'{chosen.hazard_clearance_km:.1f} km')
        m1.metric("Thermal band", chosen.thermal_range_c.replace(" to ", "…") + "°C", help=f"Illustrative thermal range: {chosen.thermal_range_c} °C")
        m2.metric("Regolith", f'{chosen.regolith_depth_m:.1f} m', help=f"Illustrative placeholder regolith depth: {chosen.regolith_depth_m:.2f} m")
        st.caption("Thermal range and regolith depth are illustrative placeholders, not Diviner/LRO retrievals.")

    with st.container(border=True):
        st.markdown("**Explainability · weighted contribution**")
        parts = pd.DataFrame({
            "Criterion":["Solar","Flatness","Ice indicator","Hazard clearance"],
            "Contribution":[chosen.sunlight_component,chosen.slope_component,chosen.ice_component,chosen.hazard_component]
        })
        figx=px.bar(parts.sort_values("Contribution"),x="Contribution",y="Criterion",orientation="h",
                    color="Contribution",color_continuous_scale=["#26364b","#63e6e2","#b7f36b"])
        figx.update_layout(height=210,margin=dict(l=0,r=0,t=5,b=0),paper_bgcolor="rgba(0,0,0,0)",
                           plot_bgcolor="rgba(0,0,0,0)",font_color="#a9bed1",coloraxis_showscale=False,
                           xaxis=dict(title="Weighted points",gridcolor="#1e3045"),yaxis=dict(title=""))
        st.plotly_chart(figx,use_container_width=True,config={"displayModeBar":False})
        st.caption("These are weighted MCDA contributions, not SHAP values. No trained ML model is used.")

# ---------- Comparison + planner ----------
st.markdown("---")
tab1, tab2, tab3, tab4 = st.tabs(["◎ SITE COMPARISON", "⌖ BASE LAYOUT CONCEPT", "◈ 3D TERRAIN LAB", "▤ DATA & METHODS"])
with tab1:
    st.markdown("#### Candidate comparison matrix")
    compare = ranked.head(3)[["site_name","slope_deg","illumination_pct","earth_visibility_pct","comm_blackout_hr","hazard_clearance_km","suitability_score"]].copy()
    compare.columns = ["Candidate","Slope (°)","Illumination (%)","Earth visibility (%)","Comm blackout (h)","Hazard clearance (km)","Score"]
    st.dataframe(compare.round(1),use_container_width=True,hide_index=True)
    figc=px.scatter(ranked,x="slope_deg",y="illumination_pct",size="suitability_score",color="suitability_score",
                    hover_name="site_name",labels={"slope_deg":"Slope (°)","illumination_pct":"Illumination (%)"},
                    color_continuous_scale=["#ff6b78","#ffc66d","#b7f36b"])
    figc.update_layout(height=300,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#a9bed1")
    st.plotly_chart(figc,use_container_width=True)
with tab2:
    st.markdown("#### Conceptual base-layout auto-planner")
    st.info("Schematic placement concept only. It does not calculate plume ejecta, line-of-sight terrain occlusion, thermal stability, structural loads, or safe separation distances.")
    separation = st.slider("Conceptual landing-pad separation (km)",1.0,5.0,2.0,0.25)
    layout_fig=go.Figure()
    layout_fig.add_trace(go.Scatter(x=[0,separation,0.35],y=[0,0,1.2],mode="markers+text",
        marker=dict(size=[25,22,20],color=["#63e6e2","#ff8b8b","#b7f36b"],symbol=["circle","square","diamond"]),
        text=["Habitat modules","Landing pad","Solar array tower"],textposition="top center",
        hovertemplate="%{text}<extra></extra>"))
    layout_fig.add_shape(type="circle",x0=-.4,y0=-.4,x1=.4,y1=.4,line=dict(color="#63e6e2",dash="dot"))
    layout_fig.update_layout(height=330,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(title="Conceptual distance (km)",range=[-1,separation+1],gridcolor="#1e3045"),
        yaxis=dict(title="Conceptual offset (km)",range=[-1.5,2],gridcolor="#1e3045",scaleanchor="x"),
        font_color="#a9bed1",showlegend=False)
    st.plotly_chart(layout_fig,use_container_width=True)
    st.caption(f"Illustrative layout: landing pad offset {separation:.2f} km from habitat reference point. This is a user-set concept, not an optimized plume-safe solution.")
with tab3:
    st.markdown("#### Enhanced lunar terrain explorer")
    st.caption("High-detail procedural crater field with interactive lighting, terrain layers and candidate-site markers. Geometry and telemetry are synthetic demonstration data, not a measured lunar DEM.")

    ctl1, ctl2, ctl3, ctl4 = st.columns([1.05, 1.0, 1.0, 1.25])
    with ctl1:
        sun_az = st.slider("Sun azimuth (°)", 0, 359, 135, 1, key="terrain_sun_az")
    with ctl2:
        sun_el = st.slider("Sun elevation (°)", 2, 45, 18, 1, key="terrain_sun_el")
    with ctl3:
        exaggeration = st.slider("Vertical exaggeration", 0.5, 3.0, 1.4, 0.1, key="terrain_exag")
    with ctl4:
        terrain_layer = st.selectbox("Terrain visualization", ["Elevation & relief", "Simulated illumination", "Slope / roughness", "Site suitability"], key="terrain_layer")

    # Deterministic synthetic terrain geometry is cached; lighting is recalculated per Sun setting.
    axis, X, Y, Z, dz_dx, dz_dy, slope, roughness = cached_terrain_geometry(float(exaggeration))
    # Surface gradients provide an illustrative normal/light proxy.
    az = math.radians(sun_az)
    el = math.radians(sun_el)
    sun_vec = np.array([math.cos(az)*math.cos(el), math.sin(az)*math.cos(el), math.sin(el)])
    normals = np.dstack((-dz_dx, -dz_dy, np.ones_like(Z)))
    normals /= np.maximum(np.linalg.norm(normals, axis=2, keepdims=True), 1e-9)
    illumination = np.clip(np.sum(normals * sun_vec, axis=2), 0, 1) * 100
    suitability_field = np.clip(100 - 1.55*slope - 0.35*roughness + 0.12*illumination, 0, 100)

    if terrain_layer == "Elevation & relief":
        surface_values, scale, cmin, cmax, cb_title = Z, "Cividis", float(Z.min()), float(Z.max()), "Relative elevation"
    elif terrain_layer == "Simulated illumination":
        surface_values, scale, cmin, cmax, cb_title = illumination, "Solar", 0, 100, "Light proxy (%)"
    elif terrain_layer == "Slope / roughness":
        surface_values, scale, cmin, cmax, cb_title = roughness, [[0,"#b7f36b"],[0.5,"#ffc66d"],[1,"#ff6b78"]], 0, 100, "Relative roughness"
    else:
        surface_values, scale, cmin, cmax, cb_title = suitability_field, [[0,"#7d2738"],[0.45,"#b77a42"],[0.7,"#8eaa56"],[1,"#b7f36b"]], 0, 100, "Illustrative score"

    # Keep candidate coordinates consistent with the 2.5D mission viewport above.
    coords = [(-2.4,1.5),(-.8,.3),(1.2,-1.3),(2.6,1.0),(.3,2.7),(-2.0,-2.0)]
    site_x, site_y, site_names, site_scores = [], [], [], []
    for _, row in ranked.iterrows():
        sx, sy = coords[list(raw.site_name).index(row.site_name)]
        site_x.append(sx); site_y.append(sy)
        site_names.append(row.site_name)
        site_scores.append(float(row.suitability_score))
    selected_idx = list(raw.site_name).index(selected)
    selected_x, selected_y = coords[selected_idx]
    selected_z = float(Z[np.abs(axis-selected_y).argmin(), np.abs(axis-selected_x).argmin()]) + 0.08

    terrain = go.Figure()
    terrain.add_trace(go.Surface(
        x=X, y=Y, z=Z, surfacecolor=surface_values, colorscale=scale,
        cmin=cmin, cmax=cmax, showscale=True,
        colorbar=dict(title=dict(text=cb_title, side="top", font=dict(color="#c4d5e5", size=10)),
                      tickfont=dict(color="#a9bed1", size=9), thickness=12, len=0.68, x=1.02, xanchor="left", y=0.46),
        lighting=dict(ambient=0.28, diffuse=0.88, specular=0.12, roughness=0.96, fresnel=0.04),
        lightposition=dict(x=8.0*sun_vec[0], y=8.0*sun_vec[1], z=8.0*sun_vec[2]),
        hovertemplate="Local X: %{x:.2f} km<br>Local Y: %{y:.2f} km<br>Relative elevation: %{z:.2f}<extra></extra>"
    ))
    terrain.add_trace(go.Scatter3d(
        x=site_x, y=site_y,
        z=[float(Z[np.abs(axis-y).argmin(), np.abs(axis-x).argmin()]) + 0.07 for x,y in zip(site_x,site_y)],
        mode="markers+text", text=[n.replace("Demo ", "") for n in site_names],
        textposition="top center", textfont=dict(size=9, color="#eaf7ff"),
        marker=dict(size=[8 if n == selected else 5 for n in site_names],
                    color=["#b7f36b" if n == selected else "#63e6e2" for n in site_names],
                    symbol="diamond", line=dict(color="#07111d", width=1)),
        customdata=np.array([[n, score] for n,score in zip(site_names,site_scores)], dtype=object),
        hovertemplate="<b>%{customdata[0]}</b><br>Demo suitability: %{customdata[1]:.1f}/100<extra></extra>",
        name="Candidate sites"
    ))
    terrain.add_trace(go.Scatter3d(
        x=[selected_x], y=[selected_y], z=[selected_z], mode="markers",
        marker=dict(size=13, color="#ffc66d", symbol="circle-open", line=dict(width=3, color="#ffc66d")),
        name="Selected candidate", hoverinfo="skip"
    ))
    terrain.update_layout(
        height=720, autosize=True, margin=dict(l=0, r=105, t=18, b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#a9bed1", family="Space Grotesk, sans-serif"),
        scene=dict(
            xaxis_title="Local X (km)", yaxis_title="Local Y (km)", zaxis_title="Relative elevation",
            bgcolor="rgba(0,0,0,0)", aspectmode="manual", aspectratio=dict(x=1.25,y=1.25,z=0.62),
            camera=dict(eye=dict(x=1.65,y=1.65,z=1.12), center=dict(x=0,y=0,z=0)),
            xaxis=dict(gridcolor="#26384b", zerolinecolor="#26384b", backgroundcolor="rgba(0,0,0,0)"),
            yaxis=dict(gridcolor="#26384b", zerolinecolor="#26384b", backgroundcolor="rgba(0,0,0,0)"),
            zaxis=dict(gridcolor="#26384b", zerolinecolor="#26384b", backgroundcolor="rgba(0,0,0,0)"),
        ),
        legend=dict(orientation="h", y=0.01, x=0.02, bgcolor="rgba(7,11,19,.55)", font=dict(size=10)),
        title=dict(text="LUNAR CRATER FIELD · TERRAIN & SITE OVERLAY", font=dict(size=14,color="#63e6e2"),x=0.02)
    )
    st.plotly_chart(terrain, use_container_width=True, config={"displaylogo":False, "modeBarButtonsToRemove":["lasso2d", "select2d"], "scrollZoom":True, "responsive":True})

    stat1, stat2, stat3, stat4 = st.columns(4)
    stat1.metric("Terrain grid", "145 × 145")
    stat2.metric("Sun direction", f"{sun_az}° / {sun_el}°")
    stat3.metric("Selected site", selected.replace("Demo ", ""))
    stat4.metric("Terrain layer", terrain_layer)
    st.caption("Controls: drag to rotate · scroll to zoom · double-click to reset. Candidate locations are schematic and mapped onto the synthetic surface. Lighting and suitability layers are illustrative proxies, not validated lunar physics or engineering assessments.")
    st.info("Scientific note: this is procedural geometry, not LOLA elevation data. Sun direction is a user-controlled visualization input; shadows are not ray-traced and the suitability layer is not the mission MCDA model.")

with tab4:
    st.markdown("#### Dataset provenance and scientific limitations")
    st.markdown("""
    - **Bundled candidate data:** synthetic demo records created for software testing.
    - **Terrain viewport:** procedural crater-like surface generated in code; not LOLA DEM.
    - **Illumination scrubber:** illustrative periodic signal; not a Sun ephemeris or ray-traced shadow model.
    - **Thermal and regolith fields:** placeholder values for interface demonstration.
    - **Scoring:** transparent weighted-sum MCDA with min-max normalization and user-defined constraint penalties.
    - **Explainability:** weighted contributions are shown; these are not SHAP explanations.

    For a research-grade extension, ingest traceable NASA PDS/LRO products, preserve product IDs and coordinate systems, derive slope from a DEM, model illumination over time, quantify uncertainty, and validate against published sources.
    """)
    st.markdown("[NASA Planetary Data System](https://pds.nasa.gov/) · [Lunar Reconnaissance Orbiter](https://science.nasa.gov/mission/lro/) · [NASA Moon Trek](https://trek.nasa.gov/moon/)")

st.markdown('<div style="text-align:center;color:#627b91;font: .65rem DM Mono,monospace;padding:18px 0 5px">MOONFORGE · EDUCATIONAL PROTOTYPE · NOT FOR FLIGHT OR OPERATIONAL SITE CERTIFICATION</div>',unsafe_allow_html=True)
