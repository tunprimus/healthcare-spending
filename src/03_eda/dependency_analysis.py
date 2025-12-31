#!/usr/bin/env python3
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
from src.utils.bivariate_stats import bivariate_stats

PATH_TO_SQLITE_DB = realpath(expanduser(global_directories["data_dir"] / "database" / "data_storage.sqlite"))

print(PATH_TO_SQLITE_DB)

gold_table = "gold_price_data"
bitcoin_table = "bitcoin_price_data"
health_spend_table = "abridged_healthcare_spending_data"
commodities_table = "world_bank_commodity_prices_data"
ghed_table = "ghed_in_gold_btc"


ghed_query = f"""
SELECT *
FROM
	{ghed_table}
;
"""

ghed_in_gold_btc_data = display_table_exec_result(table_name=f"{ghed_table}", db_path=PATH_TO_SQLITE_DB, return_df=True,query_to_exec=ghed_query,)

ghed_in_gold_btc_data.drop(columns=["id", "ulid_uuidv7", "created_at", "updated_at", "deleted_at"], inplace=True)


bivariate_stats(df=ghed_in_gold_btc_data, label="year")

bivariate_stats(df=ghed_in_gold_btc_data, label="location")

bivariate_stats(df=ghed_in_gold_btc_data, label="region")

bivariate_stats(df=ghed_in_gold_btc_data, label="income_grp")

printdf(ghed_in_gold_btc_data.corr())

sns.heatmap(ghed_in_gold_btc_data.corr(), annot=False, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1, center=0)


