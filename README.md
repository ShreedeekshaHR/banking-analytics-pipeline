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


# Banking Analytics Pipeline

End-to-end analytics pipeline on the Berka Czech bank dataset (PKDD'99, anonymized):
raw files -> Snowflake -> dbt (staging, marts, tests) -> Tableau Public dashboard.

**Live dashboard:** <div class='tableauPlaceholder' id='viz1798650886354' style='position: relative'><noscript><a href='#'><img alt='Dashboard 1 ' src='https:&#47;&#47;public.tableau.com&#47;static&#47;images&#47;Ba&#47;BankingAnalyticsBerka&#47;Dashboard1&#47;1_rss.png' style='border: none' /></a></noscript><object class='tableauViz'  style='display:none;'><param name='host_url' value='https%3A%2F%2Fpublic.tableau.com%2F' /> <param name='embed_code_version' value='3' /> <param name='site_root' value='' /><param name='name' value='BankingAnalyticsBerka&#47;Dashboard1' /><param name='tabs' value='no' /><param name='toolbar' value='yes' /><param name='static_image' value='https:&#47;&#47;public.tableau.com&#47;static&#47;images&#47;Ba&#47;BankingAnalyticsBerka&#47;Dashboard1&#47;1.png' /> <param name='animate_transition' value='yes' /><param name='display_static_image' value='yes' /><param name='display_spinner' value='yes' /><param name='display_overlay' value='yes' /><param name='display_count' value='yes' /><param name='language' value='en-US' /><param name='filter' value='publish=yes' /></object></div>     

**Live dashboard:** [View on Tableau Public](<div class='tableauPlaceholder' id='viz1798650886354' style='position: relative'><noscript><a href='#'><img alt='Dashboard 1 ' src='https:&#47;&#47;public.tableau.com&#47;static&#47;images&#47;Ba&#47;BankingAnalyticsBerka&#47;Dashboard1&#47;1_rss.png' style='border: none' /></a></noscript><object class='tableauViz'  style='display:none;'><param name='host_url' value='https%3A%2F%2Fpublic.tableau.com%2F' /> <param name='embed_code_version' value='3' /> <param name='site_root' value='' /><param name='name' value='BankingAnalyticsBerka&#47;Dashboard1' /><param name='tabs' value='no' /><param name='toolbar' value='yes' /><param name='static_image' value='https:&#47;&#47;public.tableau.com&#47;static&#47;images&#47;Ba&#47;BankingAnalyticsBerka&#47;Dashboard1&#47;1.png' /> <param name='animate_transition' value='yes' /><param name='display_static_image' value='yes' /><param name='display_spinner' value='yes' /><param name='display_overlay' value='yes' /><param name='display_count' value='yes' /><param name='language' value='en-US' /><param name='filter' value='publish=yes' /></object></div>                <script type='text/javascript'>                    var divElement = document.getElementById('viz1798650886354');                    var vizElement = divElement.getElementsByTagName('object')[0];                    if ( divElement.offsetWidth > 800 ) { vizElement.style.width='1000px';vizElement.style.height='727px';} else if ( divElement.offsetWidth > 500 ) { vizElement.style.width='1000px';vizElement.style.height='727px';} else { vizElement.style.width='100%';vizElement.style.height='1577px';}                     var scriptElement = document.createElement('script');                    scriptElement.src = 'https://public.tableau.com/javascripts/api/viz_v1.js';                    vizElement.parentNode.insertBefore(scriptElement, vizElement);                </script>)

## Pipeline
1. `load_to_snowflake.py` loads 8 raw tables (1M+ transactions) into Snowflake `RAW`
2. dbt staging models clean names and dates, decode gender and birth date, and translate Czech labels
3. 29 dbt tests (unique keys, not null, valid relationships, accepted values) all pass
4. dbt marts: `mart_account_summary` and `mart_monthly_account_activity`
5. `export_marts.py` exports the marts to CSV for the Tableau Public dashboard

## Stack
Python, pandas, Snowflake, dbt-core, Tableau Public, GitHub
