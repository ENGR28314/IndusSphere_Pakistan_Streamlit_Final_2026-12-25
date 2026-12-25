"""Pakistan glacier reference inventory for the IndusSphere Mountain section.

National totals and basin hierarchy are attributed to the EvK2CNR/UNDP
'Glaciers and Students' Sentinel-2 inventory (Version 1.0; imagery snapshot
2022, published 2024). Individual glacier lengths and point coordinates below
are approximate reference values supplied for this project and require
validation against authoritative glacier outlines before survey-grade use.
"""
from __future__ import annotations
import pandas as pd

INVENTORY_TOTAL = 13_032
INVENTORY_AREA_KM2 = 13_546.93
INVENTORY_VERSION = "EvK2CNR / UNDP / Glaciers and Students, Version 1.0"
IMAGERY_SNAPSHOT = "2022 Sentinel-2 imagery; inventory published 2024"
MAJOR_BASINS = ["Gilgit", "Indus", "Jhelum", "Kabul", "Tarim"]
SUB_BASINS = ["Astore", "Chitral", "Gilgit", "Hunza", "Indus", "Jhelum", "Neelum", "Shaksgam", "Shigar", "Shingo", "Shyok", "Swat"]

GLACIERS = [
 {"name":"Siachen","mountain_range":"Karakoram (Eastern)","basin":"Shyok / Nubra","sub_basin":"Shyok","length_km":76.0,"latitude":35.4212,"longitude":77.1095,"notes":"Eastern Karakoram glacier; located in the Siachen area of the wider disputed region.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Biafo","mountain_range":"Karakoram (Panmah)","basin":"Indus","sub_basin":"Shigar","length_km":67.0,"latitude":35.6833,"longitude":75.9167,"notes":"Associated with Snow Lake and the Biafo–Hispar ice corridor.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Baltoro","mountain_range":"Karakoram (Baltoro)","basin":"Indus","sub_basin":"Shigar","length_km":63.0,"latitude":35.7364,"longitude":76.3808,"notes":"Major glacier of the central Karakoram; K2 and Concordia region.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Batura","mountain_range":"Karakoram (Batura)","basin":"Gilgit","sub_basin":"Hunza","length_km":57.0,"latitude":36.5167,"longitude":74.6667,"notes":"Upper Hunza / Gojal glacier system.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Hispar","mountain_range":"Karakoram (Hispar)","basin":"Gilgit","sub_basin":"Hunza","length_km":49.0,"latitude":36.1167,"longitude":75.2333,"notes":"Forms the Biafo–Hispar ice corridor with Biafo Glacier.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Chogo Lungma","mountain_range":"Karakoram (Spantik)","basin":"Indus","sub_basin":"Shigar","length_km":47.0,"latitude":35.8833,"longitude":75.1500,"notes":"Spantik–Haramosh sector; published length varies by source and measurement method.","length_status":"Approximate; published values vary","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Khurdopin","mountain_range":"Karakoram","basin":"Gilgit","sub_basin":"Hunza","length_km":40.0,"latitude":36.3500,"longitude":75.4667,"notes":"Shimshal drainage; glacier-surge and glacial-lake monitoring are relevant research topics.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Yazghil","mountain_range":"Karakoram","basin":"Gilgit","sub_basin":"Hunza","length_km":30.0,"latitude":36.4167,"longitude":75.3333,"notes":"Shimshal drainage system.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Panmah","mountain_range":"Karakoram","basin":"Indus","sub_basin":"Shigar","length_km":27.0,"latitude":35.8500,"longitude":76.0333,"notes":"Glacier system north of the Baltoro region.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Passu","mountain_range":"Karakoram (Batura)","basin":"Gilgit","sub_basin":"Hunza","length_km":24.0,"latitude":36.4667,"longitude":74.7667,"notes":"Upper Hunza glacier near the Karakoram Highway corridor.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Barpu / Hoper","mountain_range":"Karakoram","basin":"Gilgit","sub_basin":"Hunza","length_km":18.0,"latitude":36.1833,"longitude":74.8167,"notes":"Nagar valley glacier complex; combined naming/extent should be checked against inventory polygons.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Shishper","mountain_range":"Karakoram (Batura)","basin":"Gilgit","sub_basin":"Hunza","length_km":15.0,"latitude":36.3667,"longitude":74.6167,"notes":"Hassanabad / Hunza glacier; associated glacial-lake outburst flood monitoring is documented.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Ghulkin","mountain_range":"Karakoram (Batura)","basin":"Gilgit","sub_basin":"Hunza","length_km":14.0,"latitude":36.4167,"longitude":74.7833,"notes":"Gojal / Upper Hunza glacier.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Trango","mountain_range":"Karakoram (Baltoro)","basin":"Indus","sub_basin":"Shigar","length_km":12.0,"latitude":35.8000,"longitude":76.1333,"notes":"Glacier and ice features in the Trango Towers sector.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Vigne","mountain_range":"Karakoram","basin":"Indus","sub_basin":"Shigar","length_km":10.0,"latitude":35.6406,"longitude":76.7394,"notes":"Baltoro-region tributary glacier; associated with the Gondogoro area.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Chiantar","mountain_range":"Hindu Kush / Hindu Raj","basin":"Kabul / Gilgit","sub_basin":"Chitral","length_km":33.8,"latitude":36.8333,"longitude":73.7500,"notes":"Yarkhun Valley / northern Chitral glacier system.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Tirich","mountain_range":"Hindu Kush","basin":"Kabul","sub_basin":"Chitral","length_km":29.0,"latitude":36.2667,"longitude":71.8833,"notes":"Tirich Mir massif glacier system.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Atrak","mountain_range":"Hindu Kush","basin":"Kabul","sub_basin":"Chitral","length_km":29.0,"latitude":36.3833,"longitude":71.9500,"notes":"Northern Chitral glacier system; extent and name require inventory cross-check.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Karanbar","mountain_range":"Hindu Raj","basin":"Gilgit / Kabul","sub_basin":"Gilgit","length_km":25.5,"latitude":36.6833,"longitude":73.6333,"notes":"Hindu Raj highlands; nearby Karambar Lake and connected drainage are regional context.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Darkut","mountain_range":"Hindu Raj","basin":"Gilgit","sub_basin":"Gilgit","length_km":16.0,"latitude":36.6667,"longitude":73.4333,"notes":"Yasin / Ghizer area glacier.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Rupal (Toshain)","mountain_range":"Western Himalaya","basin":"Indus","sub_basin":"Astore","length_km":15.0,"latitude":35.1000,"longitude":74.4000,"notes":"South face of the Nanga Parbat massif.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Raikot","mountain_range":"Western Himalaya","basin":"Indus","sub_basin":"Indus","length_km":14.0,"latitude":35.3333,"longitude":74.6000,"notes":"North face of Nanga Parbat / Diamer region.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Sachen","mountain_range":"Western Himalaya","basin":"Indus","sub_basin":"Astore","length_km":11.0,"latitude":35.2833,"longitude":74.7333,"notes":"Astore region glacier; named point is approximate.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
 {"name":"Shounter","mountain_range":"Western Himalaya","basin":"Jhelum","sub_basin":"Neelum","length_km":6.0,"latitude":34.9667,"longitude":74.5167,"notes":"Neelum / Shounter valley glacier system in Azad Jammu and Kashmir.","length_status":"Approximate reference length","coordinate_status":"Approximate point; not glacier outline"},
]

def glacier_dataframe() -> pd.DataFrame:
    return pd.DataFrame(GLACIERS).copy()
