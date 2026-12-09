import knime.scripting.io as knio

df = knio.input_tables[0].to_pandas()
df["Total"] = df["Number A"] + df["Number B"]
knio.output_tables[0] = knio.Table.from_pandas(df)
