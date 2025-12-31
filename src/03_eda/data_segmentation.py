#!/usr/bin/env python3
import matplotlib.pyplot as plt
import seaborn as sns
import sys
try:
    import fireducks.pandas as pd
except ImportError:
    import pandas as pd
    pd.set_option("mode.copy_on_write", True)
from os.path import expanduser, realpath
from pathlib import Path
from matplotlib_inline.backend_inline import set_matplotlib_formats
set_matplotlib_formats("svg")

proj_dir_path = Path.cwd().parent.parent
proj_dir_name = Path.cwd().parent.parent.name
sys.path.append(realpath(expanduser(proj_dir_path)))

print(str(Path.cwd().parent.parent.parent.parent.parent / "snippets_n_gists" / "data_utils"))

sys.path.append(realpath(expanduser(Path.cwd().parent.parent.parent.parent.parent / "snippets_n_gists" / "data_utils")))

print(f"Project directory name is: {proj_dir_name}")

from src.config.config import global_directories
from src.utils.display import printdf
from multi_rdbm_executor import display_table_exec_result

PATH_TO_SQLITE_DB = realpath(expanduser(global_directories["data_dir"] / "database" / "data_storage.sqlite"))

print(PATH_TO_SQLITE_DB)

gold_table = "gold_price_data"
bitcoin_table = "bitcoin_price_data"
health_spend_table = "abridged_healthcare_spending_data"
health_spend_metadata = "abridged_healthcare_spending_metadata"
commodities_table = "world_bank_commodity_prices_data"
ghed_table = "ghed_in_gold_btc"

get_all_column_names_query = f"""
SELECT
	name
FROM
	pragma_table_info('{ghed_table}')
;
"""

get_all_column_names_query_result = display_table_exec_result(table_name=f"{ghed_table}", db_path=PATH_TO_SQLITE_DB, return_df=True,query_to_exec=get_all_column_names_query,)

printdf(get_all_column_names_query_result)

# Get columns metadata
variable_n_metadata_query = f"""
WITH metadata_info AS (
    SELECT
        variable_code,
        variable_name,
        unit,
        currency
    FROM
        {health_spend_metadata}
),

column_info AS (
    SELECT
        name AS column_name
    FROM
        pragma_table_info('{ghed_table}')
)

SELECT
    column_info.column_name,
    metadata_info.variable_name,
    metadata_info.unit,
    metadata_info.currency
FROM
    metadata_info
    JOIN column_info ON metadata_info.variable_code = column_info.column_name
;
"""

variable_n_metadata_query_result = display_table_exec_result(table_name=f"{ghed_table}", db_path=PATH_TO_SQLITE_DB, return_df=True,query_to_exec=variable_n_metadata_query,)

printdf(variable_n_metadata_query_result)


health_spendings_query = f"""
SELECT
    year,
    location,
    region,
    income_grp,
    che_usd,
    che_usd_in_gold,
    che_usd_in_btc,
    che_pc_usd,
    che_pc_usd_in_gold,
    che_pc_usd_in_btc,
    gghed_usd,
    gghed_usd_in_gold,
    gghed_usd_in_btc,
    pvtd_pc_usd,
    pvtd_pc_usd_in_gold,
    pvtd_pc_usd_in_btc,
    oop_pc_usd,
    oop_pc_usd_in_gold,
    oop_pc_usd_in_btc,
    gdp_usd2022_pc,
    gdp_usd2022_pc_in_gold,
    gdp_usd2022_pc_in_btc,
    usd_per_troy_oz,
    usd_per_btc
FROM
    {ghed_table}
;
"""

health_spendings_query_result = display_table_exec_result(table_name=f"{ghed_table}", db_path=PATH_TO_SQLITE_DB, return_df=True,query_to_exec=health_spendings_query,)



year_region_loc_grp = health_spendings_query_result.groupby(["year", "region", "location"]).mean().reset_index()

printdf(year_region_loc_grp)

year_region_loc_grp_cols_to_check = year_region_loc_grp.columns.tolist()

year_region_loc_grp_cols_to_check.remove("year")

year_region_loc_grp_cols_to_check.remove("region")

year_region_loc_grp_cols_to_check.remove("location")


for item in year_region_loc_grp_cols_to_check:
    sns.lineplot(data=year_region_loc_grp, x="year", y=item, hue="region", errorbar=None)
    plt.title(f"Trend of `{item}` Over Time by Region")
    sns.despine()
    plt.tight_layout()
    plt.show()

