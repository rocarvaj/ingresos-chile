import polars as pl

df = pl.read_csv('data/esi_2024.csv', schema_overrides={'id_identificacion': pl.String})
