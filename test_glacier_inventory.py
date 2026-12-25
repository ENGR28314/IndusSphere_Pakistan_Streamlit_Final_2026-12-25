from glacier_data import (GLACIERS, INVENTORY_TOTAL, INVENTORY_AREA_KM2,
                           MAJOR_BASINS, SUB_BASINS, glacier_dataframe)


def test_national_inventory_baseline():
    assert INVENTORY_TOTAL == 13032
    assert round(INVENTORY_AREA_KM2, 2) == 13546.93


def test_basin_hierarchy():
    assert len(MAJOR_BASINS) == 5
    assert len(SUB_BASINS) == 12
    assert {"Astore", "Chitral", "Gilgit", "Hunza", "Indus", "Jhelum", "Neelum", "Shaksgam", "Shigar", "Shingo", "Shyok", "Swat"} == set(SUB_BASINS)


def test_named_glacier_register_coordinates_and_lengths():
    df = glacier_dataframe()
    assert len(df) == len(GLACIERS) == 24
    assert df.name.is_unique
    assert df.latitude.between(23, 38).all()
    assert df.longitude.between(60, 80).all()
    assert (df.length_km > 0).all()
    assert {"Siachen", "Biafo", "Baltoro", "Batura", "Chiantar", "Shounter"}.issubset(set(df.name))
