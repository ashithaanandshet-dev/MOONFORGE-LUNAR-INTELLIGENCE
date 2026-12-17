# Dataset format

The bundled `sample_candidate_sites.csv` is **synthetic illustrative demo data** created only to exercise the software. It is not NASA data, does not represent measured lunar coordinates or conditions, and must not be cited as scientific evidence.

Upload a CSV with these columns to the dashboard:

| Column | Unit / meaning |
|---|---|
| `site_name` | Candidate identifier |
| `latitude_deg` | Selenographic latitude in degrees |
| `longitude_deg` | Selenographic longitude in degrees |
| `sunlight_hours_per_day` | Estimated sunlight duration, hours/day |
| `slope_deg` | Local terrain slope, degrees |
| `ice_evidence_score` | User-defined evidence indicator, 0–100; document its source and definition |
| `hazard_clearance_km` | Distance to nearest mapped hazard, km |

For research use, preserve source product IDs, map projections, spatial resolution, acquisition/observation time, coordinate conventions, processing steps, uncertainty, and citations. Do not combine datasets with different coordinate systems or spatial scales without proper reprojection and resampling.
