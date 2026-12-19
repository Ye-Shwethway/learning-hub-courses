# Selecting Columns, `iloc` & `loc`

- `df["col"]` returns a single `Series`; `df[["col1", "col2"]]` returns a sub-`DataFrame`.
- **`iloc`** selects by **integer position** (0-based, end-exclusive like Python slices): `df.iloc[0:2, 0:2]`.
- **`loc`** selects by **index & column labels** (end-inclusive!): `df.loc["row_a":"row_b", ["name", "fee"]]`.

In pandas 3.x (with Copy-on-Write), always use `df.loc[row_selector, "col"] = value` for updates rather than chained `df[...]["col"] = value`.
