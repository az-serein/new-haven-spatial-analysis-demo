#!/usr/bin/env python3
"""Build a deterministic, lightweight New Haven building-data explorer."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import geopandas as gpd
import plotly.express as px
from shapely.geometry import box


DEFAULT_BBOX = (-72.95128, 41.28619, -72.87661, 41.33416)
DISPLAY_COLUMNS = ["height", "Area", "Volume", "Surface", "geometry"]
DOCUMENT_HEAD = """<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="referrer" content="strict-origin-when-cross-origin" />
<meta name="description" content="Interactive New Haven building-data explorer" />
<title>New Haven Building Data</title>
<style>html, body { margin: 0; padding: 0; width: 100%; font-family: system-ui, sans-serif; } .data-note { padding: 10px 16px 14px; color: #3b4652; background: #fff; font-size: 12px; line-height: 1.5; } .data-note a { color: #245c51; }</style>
</head>"""

ATTRIBUTION_NOTICE = """<body>
<aside class="data-note">Modified, spatially filtered building-data subset derived from <a href="https://doi.org/10.5281/zenodo.11156602" target="_blank" rel="noopener noreferrer">Kamath et al. (2024), UT-GLOBUS</a> (<a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="license noopener noreferrer">CC BY 4.0</a>). Building attributes are modeled estimates, not surveyed facts. Height controls the color scale; hover for height, area, volume, and surface. Basemap © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener noreferrer">OpenStreetMap contributors</a>.</aside>"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build the approved central New Haven/Yale-area map."
    )
    parser.add_argument("--input", required=True, type=Path, help="Source GeoPackage")
    parser.add_argument(
        "--output",
        required=True,
        type=Path,
        help="Destination HTML file",
    )
    parser.add_argument("--layer", default="GLOBUS", help="GeoPackage layer")
    parser.add_argument(
        "--simplify-tolerance",
        default=0.000005,
        type=float,
        help="Geometry simplification tolerance in degrees",
    )
    return parser.parse_args()


def load_data(path: Path, layer: str, tolerance: float) -> gpd.GeoDataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"GeoPackage not found: {path}")

    source = gpd.read_file(path, layer=layer)
    if source.crs is None:
        raise ValueError("Input layer has no coordinate reference system")

    selection = source
    if selection.crs.to_epsg() != 4326:
        selection = selection.to_crs(4326)
    selection = selection.loc[
        selection.geometry.intersects(box(*DEFAULT_BBOX))
    ].copy()
    frame = selection
    missing = sorted(set(DISPLAY_COLUMNS) - set(frame.columns))
    if missing:
        raise ValueError(f"Missing expected columns: {', '.join(missing)}")

    frame = frame.loc[
        frame["height"].between(0, 100, inclusive="both"), DISPLAY_COLUMNS
    ].copy()
    frame = frame.dropna(subset=["height", "geometry"])
    frame = frame.loc[~frame.geometry.is_empty].reset_index(drop=True)

    if frame.crs.to_epsg() != 4326:
        frame = frame.to_crs(4326)

    frame["geometry"] = frame.geometry.simplify(
        tolerance, preserve_topology=True
    )
    frame = frame.loc[frame.geometry.is_valid & ~frame.geometry.is_empty].copy()

    for column in ["height", "Area", "Volume", "Surface"]:
        frame[column] = frame[column].round(2)

    frame["map_id"] = frame.index.astype(str)
    frame["building"] = "Building " + (frame.index + 1).astype(str)
    return frame


def build_figure(frame: gpd.GeoDataFrame):
    geometry = frame.set_index("map_id").geometry
    geojson = json.loads(geometry.to_json())

    figure = px.choropleth_mapbox(
        frame,
        geojson=geojson,
        locations="map_id",
        featureidkey="id",
        color="height",
        hover_name="building",
        hover_data={
            "map_id": False,
            "height": ":.2f",
            "Area": ":.2f",
            "Volume": ":.2f",
            "Surface": ":.2f",
        },
        labels={
            "height": "Height (m)",
            "Area": "Area",
            "Volume": "Volume",
            "Surface": "Surface",
        },
        color_continuous_scale="Viridis",
        range_color=(0, 60),
        mapbox_style="open-street-map",
        center={
            "lon": (DEFAULT_BBOX[0] + DEFAULT_BBOX[2]) / 2,
            "lat": (DEFAULT_BBOX[1] + DEFAULT_BBOX[3]) / 2,
        },
        zoom=12.5,
        opacity=0.72,
        title=(
            "New Haven Building Data"
            "<br><sup>Estimated height color scale · area, volume &amp; surface on hover</sup>"
        ),
    )
    figure.update_layout(
        height=780,
        margin={"r": 0, "t": 70, "l": 0, "b": 0},
        title={"x": 0.05, "xanchor": "left", "font": {"size": 20}},
        coloraxis_colorbar={"title": "Height (m)", "thickness": 16},
        annotations=[
            {
                "text": "© OpenStreetMap contributors",
                "xref": "paper",
                "yref": "paper",
                "x": 0.93,
                "y": 0.01,
                "xanchor": "right",
                "yanchor": "bottom",
                "showarrow": False,
                "font": {"size": 9, "color": "#3b4652"},
                "bgcolor": "rgba(255,255,255,0.78)",
            }
        ],
    )
    return figure


def main() -> None:
    args = parse_args()
    frame = load_data(args.input, args.layer, args.simplify_tolerance)
    figure = build_figure(frame)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    figure.write_html(
        args.output,
        include_plotlyjs="cdn",
        full_html=True,
        config={"displaylogo": False, "responsive": True, "scrollZoom": True},
        div_id="new-haven-building-data-map",
    )
    html = args.output.read_text(encoding="utf-8")
    html = html.replace('<head><meta charset="utf-8" /></head>', DOCUMENT_HEAD, 1)
    html = html.replace("<body>", ATTRIBUTION_NOTICE, 1)
    args.output.write_text(html, encoding="utf-8")
    size_mib = args.output.stat().st_size / (1024 * 1024)
    print(f"features={len(frame)}")
    print(f"output={args.output}")
    print(f"size_mib={size_mib:.2f}")


if __name__ == "__main__":
    main()
