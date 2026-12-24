# Banking Analytics Pipeline

End-to-end data pipeline on the Berka banking dataset: Snowflake, dbt and Tableau.

## Data model (Berka dataset)

8 tables from a Czech bank, about 1.06M transactions in total.

- `account` (account_id, district_id) - one row per bank account
- `client` (client_id, district_id) - one row per customer
- `disp` (disp_id, client_id, account_id) - bridge table: which client can act on which account
- `card` (card_id, disp_id) - cards issued to a disposition
- `loan`, `order`, `trans` (all have account_id) - loans, standing orders, transactions
- `district` (A1 = district_id) - region demographics

Relationships: client -> disp -> account -> loan / order / trans; card -> disp; account and client -> district.

## Data notes
- Files are semicolon-separated (.asc)
- Dates are stored as numbers like 930101 (YYMMDD) and need converting
- `district` columns are named A1..A16 and need renaming
- `client.birth_number` encodes both birth date and gender