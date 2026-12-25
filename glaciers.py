"""Streamlit renderer for the Mountain Ranges > Glaciers tab."""
from __future__ import annotations
import pandas as pd
import plotly.express as px
import streamlit as st
from glacier_data import (INVENTORY_TOTAL, INVENTORY_AREA_KM2, INVENTORY_VERSION,
                          IMAGERY_SNAPSHOT, MAJOR_BASINS, SUB_BASINS, glacier_dataframe)


def render_glaciers_tab() -> None:
    st.subheader("Pakistan Glacier Inventory & Reference Explorer")
    st.caption(f"Documented baseline: {INVENTORY_VERSION} · {IMAGERY_SNAPSHOT}")
    c1, c2, c3 = st.columns(3)
    c1.metric("Mapped glaciers", f"{INVENTORY_TOTAL:,}")
    c2.metric("Mapped glacier area", f"{INVENTORY_AREA_KM2:,.2f} km²")
    c3.metric("Inventory hierarchy", "5 basins · 12 sub-basins")
    st.info("13,032 is the documented Version 1.0 inventory count, not a known fraction of a fixed national maximum. It is a dated mapped baseline, not a continuously updated live count.")

    with st.expander("Inventory methodology and comparison notes", expanded=False):
        st.markdown("""- The EvK2CNR / UNDP **Glaciers and Students** inventory mapped glacier outlines from Sentinel-2 imagery with a 2022 imagery snapshot and was published in 2024.
- Older inventories can report different counts because imagery, mapping methods, minimum mapped area and treatment of fragmented ice bodies differ. Counts should not be compared as a direct trend without harmonised methods.
- The older figure of approximately 7,253 is retained as historical context only; official references also report other older totals (for example, ICIMOD and PMD figures), so it is not a universal baseline.
- National totals and sub-basin hierarchy are sourced from the published inventory. Individual lengths and point coordinates in the table below are approximate reference values and are not substitutes for official glacier outline polygons.""")

    df = glacier_dataframe()
    f1, f2, f3 = st.columns(3)
    basin = f1.selectbox("Major basin", ["All"] + MAJOR_BASINS, key="glacier_basin_filter")
    sub = f2.selectbox("Sub-basin", ["All"] + SUB_BASINS, key="glacier_subbasin_filter")
    range_filter = f3.selectbox("Mountain range", ["All"] + sorted(df.mountain_range.unique()), key="glacier_range_filter")
    filtered = df.copy()
    if basin != "All":
        filtered = filtered[filtered.basin.str.contains(basin, case=False, na=False)]
    if sub != "All":
        filtered = filtered[filtered.sub_basin.eq(sub)]
    if range_filter != "All":
        filtered = filtered[filtered.mountain_range.eq(range_filter)]

    t_map, t_table, t_basins, t_notes = st.tabs(["Interactive Map", "Glacier Register", "Basin Structure", "Research & Monitoring"])
    with t_map:
        if not filtered.empty:
            fig = px.scatter_geo(filtered, lat="latitude", lon="longitude", text="name", color="mountain_range", size="length_km", hover_name="name", hover_data={"basin":True,"sub_basin":True,"length_km":':.1f',"latitude":':.4f',"longitude":':.4f'}, projection="natural earth", title="Selected glacier reference locations")
            fig.update_geos(scope="asia", center={"lat":36.0,"lon":74.0}, projection_scale=5.5, showcountries=True, showland=True, showocean=True)
            fig.update_layout(height=620, margin=dict(l=0,r=0,t=45,b=0), legend_title_text="Mountain range")
            st.plotly_chart(fig, use_container_width=True)
            st.caption("Markers are approximate reference coordinates only. They do not show glacier boundaries, area, flow direction, current conditions or hazard zones.")
        else:
            st.warning("No glacier records match the selected filters.")
    with t_table:
        display = filtered[["name","mountain_range","basin","sub_basin","length_km","latitude","longitude","notes","length_status","coordinate_status"]]
        st.dataframe(display, use_container_width=True, hide_index=True)
        st.download_button("Download filtered glacier register (CSV)", display.to_csv(index=False).encode("utf-8"), "indussphere_glacier_register.csv", "text/csv")
    with t_basins:
        st.markdown("**Five major basins**")
        st.write(" · ".join(MAJOR_BASINS))
        st.markdown("**Twelve inventory sub-basins**")
        st.write(" · ".join(SUB_BASINS))
        st.caption("The inventory covers the northern mountain regions of Gilgit-Baltistan, Khyber Pakhtunkhwa and Azad Jammu & Kashmir. Basin names are reproduced from the inventory hierarchy.")
    with t_notes:
        st.markdown("""**Why glaciers matter in IndusSphere**
- Seasonal meltwater contributes to the headwater hydrology of the Indus system.
- Glacier and snow monitoring informs long-term water-resource planning, climate research and ecosystem assessment.
- Glacial-lake and slope-hazard monitoring can support disaster-risk reduction and early-warning research.
- Satellite-derived area change, surface velocity, elevation change and melt estimates require dated, documented source products and validation.

**Recommended data layers:** official Version 1.0 glacier outline polygons; time-stamped Sentinel-2/Landsat composites; glacier-lake inventory; DEM-derived elevation and slope; and verified weather-station observations. Do not infer current glacier change from this static reference register.""")
        st.markdown("**Primary sources:** [EvK2CNR project page](https://evk2cnr.org/en/projects/glacier-and-students) · [Official inventory catalogue](https://www.evk2cnr.org/en/p-e-p/other-publications/glacier-inventory) · [Government of Pakistan press release](https://pid.gov.pk/site/press_detail/27015) · [Glacier inventory PDF](https://www.evk2cnr.org/public/file/184/the-new-inventory-of-13032-glaciers-in-pakistan-gen-25.pdf).")
