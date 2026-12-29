import pandas as pd

def load(t):
    return pd.read_csv(f"data/{t}.asc", sep=";", low_memory=False)

account = load("account")
client = load("client")
disp = load("disp")
card = load("card")
loan = load("loan")
order = load("order")
trans = load("trans")
district = load("district")

print("--- Primary keys: duplicates (should be 0) ---")
for name, df, key in [
    ("account", account, "account_id"),
    ("client", client, "client_id"),
    ("disp", disp, "disp_id"),
    ("card", card, "card_id"),
    ("loan", loan, "loan_id"),
    ("order", order, "order_id"),
    ("trans", trans, "trans_id"),
]:
    print(f"{name}.{key}: {df[key].duplicated().sum()} duplicates")

print()
print("--- Foreign keys: orphan rows (should be 0) ---")
checks = [
    ("loan.account_id -> account", loan["account_id"], account["account_id"]),
    ("order.account_id -> account", order["account_id"], account["account_id"]),
    ("trans.account_id -> account", trans["account_id"], account["account_id"]),
    ("disp.account_id -> account", disp["account_id"], account["account_id"]),
    ("disp.client_id -> client", disp["client_id"], client["client_id"]),
    ("card.disp_id -> disp", card["disp_id"], disp["disp_id"]),
    ("account.district_id -> district", account["district_id"], district["A1"]),
    ("client.district_id -> district", client["district_id"], district["A1"]),
]
for name, child, parent in checks:
    orphans = (~child.isin(parent)).sum()
    print(f"{name}: {orphans} orphans out of {len(child)} rows")