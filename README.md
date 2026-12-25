# IndusSphere Pakistan — Streamlit Project

This package contains the complete Python/Streamlit analytical workspace and the integrated **🌐 Geographic Intelligence Portal**.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Streamlit opens at `http://localhost:8501`. The new Geographic Intelligence Portal is available in the left navigation. It provides 13 selectable catalogue layers, search, a Plotly map, feature details and CSV/JSON exports.

## GitHub / Streamlit Community Cloud

1. Extract this ZIP.
2. Upload the **contents** of the extracted folder into the root of your GitHub repository (not the ZIP file itself).
3. Preserve `app.py`, `data/`, `assets/`, `src/`, `.streamlit/`, requirements and all Python modules.
4. In Streamlit Community Cloud, select the repository and set the main file path to `app.py`.
5. Add any required API keys under **App settings → Secrets**. Never commit real keys to GitHub.

## Geographic data limitations

The catalogue is a reference visualization, not a survey-grade GIS. Province/territory entries are locator points, not boundary polygons; river/canal paths are simplified display traces; and asset locations do not represent surveyed extents. No SEBAL ET raster is fabricated. Add authoritative, licensed GIS data and actual GEE exports or user-uploaded geospatial rasters before professional use.

## Included capabilities

The existing IndusSphere modules, calculations, datasets, assets, SEBAL workflows, field-validation tools, IWT references, agentic assessment tools and source documents are retained. The new geography module is additive and does not replace the existing water map or other sections.


## Drone Technology & Sovereignty of Pakistan

The platform includes a policy-level module on lawful civilian drone applications, indigenous innovation, airspace governance, data sovereignty, aviation safety, counter-UAS governance, regional policy context and information integrity. It intentionally excludes weaponisation instructions, tactical attack methods, sensitive operational coordinates and counter-system defeat guidance.

The user-provided four-page late-2026 policy brief is treated as an unverified secondary source. Incident statistics, equipment claims and legal requirements must be corroborated against current official records before publication or policy use. See `DRONE_TECHNOLOGY_SOVEREIGNTY_PAKISTAN.md`.

## Mountain Ranges — Glaciers tab

The **⛰️ Mountain Ranges** page now contains two tabs: **Mountain Ranges** (the existing catalogue) and **Glaciers**. The Glaciers tab includes the EvK2CNR/UNDP 13,032-glacier / 13,546.93 km² Version 1.0 baseline, five major basins, twelve sub-basins, a filtered map of 24 selected named glaciers, a searchable/filterable reference table and CSV export. National inventory values and the curated point/length register are distinguished. The 24 named glacier coordinates and lengths are approximate references, not official outline polygons. See `PAKISTAN_GLACIER_INVENTORY_SOURCES.md`.
