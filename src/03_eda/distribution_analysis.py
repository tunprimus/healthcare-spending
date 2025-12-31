#!/usr/bin/env python3
import sys
try:
    import fireducks.pandas as pd
except ImportError:
    import pandas as pd
    pd.set_option("mode.copy_on_write", True)
from os.path import expanduser, realpath
from pathlib import Path
from ydata_profiling import ProfileReport


proj_dir_path = Path.cwd().parent.parent
proj_dir_name = Path.cwd().parent.parent.name
sys.path.append(realpath(expanduser(proj_dir_path)))

print(str(Path.cwd().parent.parent.parent.parent.parent / "snippets_n_gists" / "data_utils"))

sys.path.append(realpath(expanduser(Path.cwd().parent.parent.parent.parent.parent / "snippets_n_gists" / "data_utils")))

print(f"Project directory name is: {proj_dir_name}")

from src.config.config import global_directories
from src.utils.display import printdf
from src.visualisation.visualise import create_pygwalker_dashboard
from multi_rdbm_executor import display_table_exec_result, execute_on_database, table_snapshot
from src.utils.dynamic_import_spreadsheet_into_sqlite import process_spreadsheet_into_sqlite
from src.utils.univariate_stats import univariate_stats


PATH_TO_SQLITE_DB = realpath(expanduser(global_directories["data_dir"] / "database" / "data_storage.sqlite"))

print(PATH_TO_SQLITE_DB)

list_all_sqlite_tables_query = f"""
SELECT
    name
FROM
    sqlite_master
WHERE
    type = 'table'
;
"""

print(execute_on_database(db_path=PATH_TO_SQLITE_DB, sql_query=list_all_sqlite_tables_query))

avail_tables = (execute_on_database(db_path=PATH_TO_SQLITE_DB, sql_query=list_all_sqlite_tables_query))
print(avail_tables)

for item in avail_tables:
    print(item[0])
    table_snapshot(item[0], PATH_TO_SQLITE_DB)


gold_table = "gold_price_data"
bitcoin_table = "bitcoin_price_data"
health_spend_table = "abridged_healthcare_spending_data"
commodities_table = "world_bank_commodity_prices_data"

#============================================#
# Get gold price data
#============================================#

gold_price_data_query = f"""
SELECT
    date,
    price AS usd_per_troy_oz
FROM
    {gold_table}
WHERE
    date BETWEEN '1960-01-01' AND '2025-12-31'
;
"""

gold_price_data_from_1960_result = display_table_exec_result(table_name=f"{gold_table}", db_path=PATH_TO_SQLITE_DB, return_df=True,query_to_exec=gold_price_data_query,)

gold_price_data_from_1960_result["date"] = pd.to_datetime(gold_price_data_from_1960_result["date"])

gold_price_data_from_1960_result.sort_values(["date"], ascending=True, inplace=True)


gold_price_data = gold_price_data_from_1960_result

gold_price_data["usd_per_troy_oz"] = gold_price_data["usd_per_troy_oz"].astype(float)

gold_price_data["year"] = gold_price_data["date"].dt.year

gold_price_data["month"] = gold_price_data["date"].dt.month

gold_price_data["day"] = gold_price_data["date"].dt.day

# Get rolling average gold price

gold_price_data["rolling_avg_3_month"] = gold_price_data["usd_per_troy_oz"].rolling(window=3, min_periods=1).mean()

gold_price_data["rolling_avg_6_month"] = gold_price_data["usd_per_troy_oz"].rolling(window=6, min_periods=1).mean()

gold_price_data["rolling_avg_12_month"] = gold_price_data["usd_per_troy_oz"].rolling(window=12, min_periods=1).mean()

yearly_gold_price_data = gold_price_data.groupby(["year"]).agg({"usd_per_troy_oz": "mean", "rolling_avg_3_month": "mean", "rolling_avg_6_month": "mean", "rolling_avg_12_month": "mean"}).reset_index()

print(yearly_gold_price_data)

yearly_gold_price_data.to_parquet(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "yearly_gold_price_data.parquet")))

yearly_gold_price_data = pd.read_parquet(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "yearly_gold_price_data.parquet")))

create_pygwalker_dashboard(yearly_gold_price_data)


#============================================#
# Get Bitcoin price data
#============================================#


bitcoin_price_data_query = f"""
SELECT
    snapped_at AS date,
    price
FROM
    {bitcoin_table}
;
"""

bitcoin_price_data_query_result = display_table_exec_result(table_name=f"{bitcoin_table}", db_path=PATH_TO_SQLITE_DB, return_df=True,query_to_exec=bitcoin_price_data_query,)

bitcoin_price_data = bitcoin_price_data_query_result

bitcoin_price_data["date"] = pd.to_datetime(bitcoin_price_data["date"])

bitcoin_price_data["year"] = bitcoin_price_data["date"].dt.year

bitcoin_price_data["month"] = bitcoin_price_data["date"].dt.month

bitcoin_price_data["day"] = bitcoin_price_data["date"].dt.day

# Get rolling average bitcoin price

bitcoin_price_data["rolling_avg_3_month"] = bitcoin_price_data["price"].rolling(window=3, min_periods=1).mean()

bitcoin_price_data["rolling_avg_6_month"] = bitcoin_price_data["price"].rolling(window=6, min_periods=1).mean()

bitcoin_price_data["rolling_avg_12_month"] = bitcoin_price_data["price"].rolling(window=12, min_periods=1).mean()

yearly_bitcoin_price_data = bitcoin_price_data.groupby(["year"]).agg({"price": "mean", "rolling_avg_3_month": "mean", "rolling_avg_6_month": "mean", "rolling_avg_12_month": "mean"}).reset_index()

printdf(yearly_bitcoin_price_data)

yearly_bitcoin_price_data.to_parquet(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "yearly_bitcoin_price_data.parquet")))

yearly_bitcoin_price_data = pd.read_parquet(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "yearly_bitcoin_price_data.parquet")))

yearly_bitcoin_price_data.rename(columns={"price": "usd_per_btc"}, inplace=True)

create_pygwalker_dashboard(yearly_bitcoin_price_data)


#============================================#
# Get Healthcare spending data
#============================================#

cols_with_usd_query = f"""
SELECT
	name
FROM
	pragma_table_info('{health_spend_table}')
WHERE
	name LIKE '%usd%'
;
"""

cols_with_usd_query_result = display_table_exec_result(table_name=f"{health_spend_table}", db_path=PATH_TO_SQLITE_DB, return_df=True,query_to_exec=cols_with_usd_query,)

health_data_query = f"""
SELECT
	location,
    region,
    income AS income_grp,
    year,
    che_pc_usd,
    gghed_pc_usd
    pvtd_pc_usd,
    oop_pc_usd,
    ext_pc_usd,
    phc_usd_pc,
    phc_gghed_usd_pc,
    phc_ext_usd_pc,
    phc_pvtd_usd_pc,
    che_usd,
	gghed_usd,
	pvtd_usd,
	dis_usd,
	dis1_usd,
	dis11_usd,
	dis12_usd,
	dis13_usd,
	dis16_usd,
	dis192_usd,
	dis2_usd,
	dis21_usd,
	dis22_usd,
	dis23_usd,
	dis2nec_usd,
	dis3_usd,
	dis4_usd,
	dis5_usd,
	disnec_usd,
	dis_usd_pc,
	dis1_usd_pc,
	dis11_usd_pc,
	dis12_usd_pc,
	dis13_usd_pc,
	dis16_usd_pc,
	dis192_usd_pc,
	dis2_usd_pc,
	dis21_usd_pc,
	dis22_usd_pc,
	dis23_usd_pc,
	dis2nec_usd_pc,
	dis3_usd_pc,
	dis4_usd_pc,
	dis5_usd_pc,
	disnec_usd_pc,
	gdp_usd2022_pc,
	pfc_usd2022_pc,
	gge_usd2022_pc
FROM
	{health_spend_table}
;
"""

health_data_query_result = display_table_exec_result(table_name=f"{health_spend_table}", db_path=PATH_TO_SQLITE_DB, return_df=True,query_to_exec=health_data_query,)

#============================================#
# Combine healthcare spending to gold and Bitcoin
#============================================#

combo_df = health_data_query_result.merge(yearly_gold_price_data, on="year", how="left").merge(yearly_bitcoin_price_data, on="year", how="left")

combo_df.drop(columns=["rolling_avg_3_month_x",	"rolling_avg_6_month_x", "rolling_avg_12_month_x", "rolling_avg_3_month_y",	"rolling_avg_6_month_y",	"rolling_avg_12_month_y"], inplace=True)

combo_df.to_parquet(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "ghed-with-gold-btc.parquet")))

ghed_with_gold_btc_data = pd.read_parquet(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "ghed-with-gold-btc.parquet")))


ghed_with_gold_btc_data_profile_report = ProfileReport(ghed_with_gold_btc_data)


ghed_with_gold_btc_data_profile_report.to_html()

ghed_in_gold_btc_data = ghed_with_gold_btc_data.copy(deep=True)

cols_to_skip = set(["location", "region", "income_grp", "year", "usd_per_troy_oz", "usd_per_btc"])

for col in ghed_in_gold_btc_data.columns:
    if col not in cols_to_skip:
        ghed_in_gold_btc_data[f"{col}_in_gold"] = ghed_in_gold_btc_data[col] / ghed_in_gold_btc_data["usd_per_troy_oz"]
        ghed_in_gold_btc_data[f"{col}_in_btc"] = ghed_in_gold_btc_data[col] / ghed_in_gold_btc_data["usd_per_btc"]


ghed_in_gold_btc_data.sample(13)

for idx, val in ghed_in_gold_btc_data.iloc[1034].items():
    print(f"{idx}: {val}")

ghed_in_gold_btc_data.to_parquet(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "ghed-in-gold-btc.parquet")))

ghed_in_gold_btc_data.to_excel(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "ghed-in-gold-btc.xlsx")), index=False,)


process_spreadsheet_into_sqlite(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "ghed-in-gold-btc.xlsx")), None, PATH_TO_SQLITE_DB)

ghed_in_gold_btc_data = pd.read_parquet(realpath(expanduser(global_directories["data_dir"] / "01-interim" / "ghed-in-gold-btc.parquet")))


univariate_stats(ghed_in_gold_btc_data)

ghed_in_gold_btc_data.value_counts()
