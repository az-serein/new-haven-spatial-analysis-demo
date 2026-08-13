# Data attribution, evidence, and use

## Project evidence boundary

The archived 2024 project paper documents a U.S. subset larger than 23 GB, 413
city GeoPackages processed in parallel on HPC, and 413 city CSV outputs. The
audited local archive does not contain the national HPC pipeline source or its
runtime logs. Accordingly, this showcase does not claim a reproducible national
pipeline, a verified runtime, or an implementation detail not preserved in the
audited archive.

## UT-GLOBUS

The map is a modified, spatially filtered visualization derived from:

> Kamath, Harsh; Singh, Manmeet; Malviya, Neetiraj; Martilli, Alberto; He, Liu;
> Aliaga, Daniel; He, Cenlin; Chen, Fei; Magruder, Lori; Yang, Zong-Liang; and
> Niyogi, Dev (2024). *GLObal Building heights for Urban Studies (UT-GLOBUS)*.
> Zenodo. <https://doi.org/10.5281/zenodo.11156602>

The Zenodo dataset record identifies the data license as
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
This showcase modifies the source by selecting a central New Haven bounding
box, retaining records with estimated heights from 0 to 100 meters, simplifying
polygon geometries, rounding displayed attributes, replacing source identifiers
with sequential display labels, and packaging the result as an interactive map.

UT-GLOBUS is designed for urban modeling. Its building attributes, including
heights, must not be interpreted as surveyed, authoritative building-level facts.
This repository does not redistribute the original GeoPackage or full dataset.
The interactive HTML does embed a spatially filtered, simplified, rounded, and
re-labeled derivative subset under CC BY 4.0. Reuse of that embedded subset must
retain the UT-GLOBUS attribution, license link, and modification notice above.

Related data paper:

- Kamath et al. (2024), *Scientific Data* 11, 886.
  <https://doi.org/10.1038/s41597-024-03719-w>

## Basemap and libraries

- Basemap: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
  Interactive use must also follow the
  [OpenStreetMap tile usage policy](https://operations.osmfoundation.org/policies/tiles/).
- Interactive chart rendering: [Plotly.js](https://plotly.com/javascript/),
  loaded from Plotly's CDN by the generated demo.

The repository's MIT license covers only Xingye Zhang's showcase code, page
design, and original explanatory text. It does not relicense the embedded
UT-GLOBUS derivative subset, UT-GLOBUS-derived historical figures, tiles,
cartography, or libraries; those retain their own licenses and terms.

## Historical ESDA figures

The four PNG files under `assets/esda-*` are selected static outputs derived
from UT-GLOBUS data and extracted from Xingye Zhang's privately retained 2024
report. Their inclusion follows the UT-GLOBUS attribution and CC BY 4.0 terms
above; they are not offered as a standalone source-data redistribution.
The original 23 MB ESDA HTML is deliberately excluded because it contains a
local absolute path and large embedded arrays of derived building coordinates
and heights. The sanitized public page is a new summary, not the original course
submission.
