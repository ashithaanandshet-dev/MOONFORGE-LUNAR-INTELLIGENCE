# Scientific scope, provenance, and limitations

## What the current build contains

| Component | Current implementation | Interpretation |
|---|---|---|
| Candidate CSV | Bundled synthetic rows | Software demonstration only |
| Candidate coordinates | Illustrative values | Not verified lunar site coordinates |
| MCDA criteria | Sunlight duration, slope, user-defined ice-evidence indicator, hazard clearance | Relative ranking over the supplied rows |
| Dashboard constraints | User-adjustable thresholds and penalties | Prototype screening assumptions, not certified limits |
| 2.5D terrain | Procedurally generated crater-like field | Not a measured elevation model |
| 3D terrain | Procedural crater surface | Not LOLA or another measured DEM |
| Sun controls | User-controlled azimuth/elevation visualization inputs | Not validated lunar ephemeris calculations |
| Illumination/shadows | Gradient-based visualization proxy | Not physical ray tracing or validated shadow prediction |
| Suitability overlay in 3D | Synthetic visualization layer | Not the MCDA candidate score |
| Thermal/regolith telemetry | Illustrative placeholder values | Not Diviner/LRO retrievals or subsurface measurements |
| Explainability chart | Weighted MCDA contributions | Not SHAP and not ML model explanations |
| Base layout | Schematic component placement | Not an optimized or safety-validated layout |

## Responsible interpretation

A high score means only that a row ranks relatively well under the current data, normalization method, weights, and prototype penalties. It does not mean that the location is safe, accessible, resource-rich, or suitable for a real mission. Scores can change when the candidate dataset changes because min–max normalization is dataset-relative.

The ice-evidence field is a user-defined indicator between 0 and 100. It is not a measured ice abundance. Any future use of remote-sensing products must define the physical quantity, source instrument, processing method, spatial scale, uncertainty, and validation approach.

## Requirements for real-data integration

For each external layer, preserve at minimum:

- Archive and instrument name.
- Product identifier, version, and stable citation or URL.
- Acquisition/observation time and relevant geometry.
- Coordinate reference system, datum, map projection, and longitude convention.
- Spatial resolution, units, no-data handling, and resampling method.
- Processing steps and software versions.
- Uncertainty estimates and known limitations.

Align layers in a documented coordinate system and spatial resolution before combining them. Validate derived terrain and illumination quantities independently. Do not publish synthetic values as observations or imply that a prototype score is a mission recommendation.

## Reference data portals

- [NASA Planetary Data System](https://pds.nasa.gov/)
- [Lunar Reconnaissance Orbiter](https://science.nasa.gov/mission/lro/)
- [NASA Moon Trek](https://trek.nasa.gov/moon/)
