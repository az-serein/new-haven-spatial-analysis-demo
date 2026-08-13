# UT-GLOBUS HPC Processing and New Haven Case Study

A clean public-showcase candidate for Xingye Zhang's 2024 geospatial computing
project. The project's primary contribution was parallel HPC processing of the
UT-GLOBUS U.S. subset; New Haven is one city-scale example built from the
processed outputs.

[Open the local showcase](index.html) ·
[Open the interactive building-data map](demo/new-haven-building-data.html) ·
[Open the sanitized spatial-analysis showcase](demo/new-haven-spatial-analysis.html)

## Verified project scope

The archived 2024 paper documents:

- a U.S. UT-GLOBUS subset larger than 23 GB;
- 413 city GeoPackages processed in parallel on HPC; and
- 413 standardized CSV outputs integrating building coordinates and attributes.

The local archive does not contain the original HPC pipeline source or execution
logs. The public showcase therefore does not claim that the national pipeline is
reproducible from this repository, and it does not publish an unverified runtime.

## New Haven case study

- The browser map contains 16,379 spatially filtered building polygons from a
  central New Haven study window.
- Height controls the map color scale; hover details include height, area,
  volume, and surface.
- The separate ESDA showcase summarizes descriptive statistics, KNN spatial
  weights, Global Moran's I, LISA, a spatial-lag experiment, and the historical
  3D visualization method.
- The archived report's Global Moran's I result was 0.321 with a permutation
  p-value of 0.001. These are historical results, not a new validation run.

## Rebuild the interactive map

```bash
conda env create -f environment.yml
conda activate new-haven-map-demo
python scripts/build_lightweight_map.py \
  --input /path/to/New_Haven.gpkg \
  --output demo/new-haven-building-data.html
```

The source data is deliberately excluded. See
[DATA_ATTRIBUTION.md](DATA_ATTRIBUTION.md) for provenance, license terms,
modification notes, and limitations.

## Public-export boundary

This folder is a new showcase, not the original course archive. It excludes the
course paper, QMD/notebooks, raw and derived datasets, full-city HTML exports,
local paths, full interactive 3D coordinate arrays, caches, and private history.
The ESDA page contains selected static figures and a newly written summary only.

The code in this folder is MIT licensed. That license does not apply to
UT-GLOBUS data, OpenStreetMap data or tiles, Plotly, or the historical figure
content described in `DATA_ATTRIBUTION.md`.
