# Pakistan Glacier Inventory — sources and data-quality notes

## National baseline

The EvK2CNR / UNDP **Glaciers and Students** project reports 13,032 mapped glaciers with a combined mapped area of 13,546.93 km². The inventory is Version 1.0, derived from Sentinel-2 imagery with a 2022 imagery snapshot and published in 2024. It divides the northern inventory region into five major basins (Gilgit, Indus, Jhelum, Kabul and Tarim) and twelve sub-basins (Astore, Chitral, Gilgit, Hunza, Indus, Jhelum, Neelum, Shaksgam, Shigar, Shingo, Shyok and Swat).

Primary references:

- EvK2CNR project page: https://evk2cnr.org/en/projects/glacier-and-students
- EvK2CNR inventory catalogue: https://www.evk2cnr.org/en/p-e-p/other-publications/glacier-inventory
- EvK2CNR GeoNetwork metadata for Pakistan Glacier Inventory v1.0: https://geoportal.mountaingenius.org/geonetwork/srv/search?keyword=glaciers
- Government of Pakistan Press Information Department, 7 November 2024: https://pid.gov.pk/site/press_detail/27015
- Published inventory book (PDF): https://www.evk2cnr.org/public/file/184/the-new-inventory-of-13032-glaciers-in-pakistan-gen-25.pdf

## Important comparability note

Older glacier inventories can report lower counts because of different image dates, spatial resolution, minimum mapped-area thresholds, classification methods and treatment of fragmented glacier bodies. The often-cited approximately 7,253 figure is historical context only; official sources also cite other older totals. These counts must not be interpreted as a direct increase in ice mass or as a time-series change without harmonised methods.

## Named-glacier reference register

`data/glacier_inventory.json` and `glacier_data.py` include 24 selected named glaciers and user-supplied approximate lengths and point coordinates. These entries are a curated subset, not all 13,032 inventory polygons. The lengths and coordinates are marked approximate and have not been independently validated against the official Version 1.0 outlines. Points are not glacier extents, surveyed positions, flow paths or hazard boundaries.

The register should be replaced or enriched with official licensed glacier-outline data before area calculations, retreat-rate estimates, flow modelling, engineering design or hazard delineation. Do not infer current conditions from this static reference dataset.
