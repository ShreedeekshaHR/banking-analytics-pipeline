import getpass
import pandas as pd
import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas

account = input("Snowflake account identifier: ").strip()
user = input("Snowflake username: ").strip()
password = getpass.getpass("Snowflake password: ")

conn = snowflake.connector.connect(
    account=account,
    user=user,
    password=password,
    role="ACCOUNTADMIN",
    warehouse="BANK_WH",
    database="BANK_DB",
    schema="RAW",
)

# source file name -> Snowflake table name ("order" is a reserved word, so ORDERS)
tables = {
    "account": "ACCOUNT",
    "card": "CARD",
    "client": "CLIENT",
    "disp": "DISP",
    "district": "DISTRICT",
    "loan": "LOAN",
    "order": "ORDERS",
    "trans": "TRANS",
}

for f, target in tables.items():
    df = pd.read_csv(f"data/{f}.asc", sep=";", low_memory=False)
    df.columns = [c.upper() for c in df.columns]
    ok, nchunks, nrows, _ = write_pandas(
        conn, df, target,
        auto_create_table=True, overwrite=True, quote_identifiers=False,
    )
    print(f"{target}: loaded {nrows} rows (success={ok})")

conn.close()
print("Done.")