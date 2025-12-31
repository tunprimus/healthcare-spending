#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import sys
try:
    import fireducks.pandas as pd
except ImportError:
    import pandas as pd
    pd.set_option("mode.copy_on_write", True)
from os.path import expanduser, realpath
from pathlib import Path
from statsmodels.tsa.stattools import grangercausalitytests
from matplotlib_inline.backend_inline import set_matplotlib_formats
set_matplotlib_formats("svg")


proj_dir_path = Path.cwd().parent.parent
proj_dir_name = Path.cwd().parent.parent.name
sys.path.append(realpath(expanduser(proj_dir_path)))
sys.path.append(realpath(expanduser(Path.cwd().parent.parent.parent.parent.parent / "snippets_n_gists" / "data_utils")))

from src.config.config import global_directories, data_directories, CONSTANTS_DICT, PATH_TO_SQLITE_DB, PATH_TO_DUCKDB_DB
from src.utils.display import printdf
from src.visualisation.plot_settings import *
from src.visualisation.visualise import create_pygwalker_dashboard
from multi_rdbm_executor import display_table_exec_result

np.set_printoptions(precision=CONSTANTS_DICT["NUM_DP"])

print(PATH_TO_SQLITE_DB)

gold_table = "gold_price_data"
bitcoin_table = "bitcoin_price_data"
health_spend_table = "abridged_healthcare_spending_data"
health_spend_metadata = "abridged_healthcare_spending_metadata"
commodities_table = "world_bank_commodity_prices_data"
ghed_table = "ghed_in_gold_btc"


full_health_spendings_query = f"""
SELECT *
FROM
    {ghed_table}
;
"""

full_health_spendings_query_result = display_table_exec_result(table_name=f"{ghed_table}", db_path=PATH_TO_SQLITE_DB, return_df=True,query_to_exec=full_health_spendings_query,)

full_health_spendings_query_result.drop(columns=["id", "ulid_uuidv7", "created_at", "updated_at", "deleted_at"], inplace=True)


#=======================================#
# Hypothesis Validation
#=======================================#

year_region_loc_grp = full_health_spendings_query_result.groupby(["year", "region", "location", "income_grp"]).mean().reset_index()

year_region_loc_grp_cols_to_check = year_region_loc_grp.columns.tolist()

year_region_loc_grp_cols_to_check.remove("year")

year_region_loc_grp_cols_to_check.remove("region")

year_region_loc_grp_cols_to_check.remove("location")

year_region_loc_grp_cols_to_check.remove("income_grp")

countries = year_region_loc_grp["location"].unique().tolist()

for item in year_region_loc_grp_cols_to_check:
    sns.lineplot(data=year_region_loc_grp, x="year", y=item, hue="region", errorbar=None)
    plt.title(f"Trend of `{item}` Over Time by Region")
    sns.despine()
    plt.tight_layout()
    plt.show()


for item in year_region_loc_grp_cols_to_check:
    sns.lineplot(data=year_region_loc_grp, x="year", y=item, hue="income_grp", errorbar=None)
    plt.title(f"Trend of `{item}` Over Time by Income Group")
    sns.despine()
    plt.tight_layout()
    plt.show()

granger_df = pd.DataFrame()


for var1 in year_region_loc_grp.columns.tolist():
    for var2 in year_region_loc_grp.columns.tolist():
        if var1 != var2:
            try:
                granger_df = grangercausalitytests(year_region_loc_grp[[var1, var2]].dropna(), maxlag=7, verbose=True)
            except Exception:
                print(f"Granger Causality Test failed for `{var1}` and `{var2}`")
                continue

printdf(granger_df)
