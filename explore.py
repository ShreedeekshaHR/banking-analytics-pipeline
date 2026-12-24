import pandas as pd

tables = ["account", "card", "client", "disp", "district", "loan", "order", "trans"]

for t in tables:
    df = pd.read_csv(f"data/{t}.asc", sep=";", low_memory=False)
    print("=" * 60)
    print(t.upper(), "-", df.shape[0], "rows,", df.shape[1], "columns")
    print(list(df.columns))
    print(df.head(3).to_string())