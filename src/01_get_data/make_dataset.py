#!/usr/bin/env python3
import httpx
import numpy as np
import sys
try:
    import fireducks.pandas as pd
except ImportError:
    import pandas as pd
    pd.set_option("mode.copy_on_write", True)
from os.path import expanduser, realpath
from pathlib import Path


proj_dir_path = Path.cwd().parent.parent
proj_dir_name = Path.cwd().parent.parent.name
sys.path.append(realpath(expanduser(proj_dir_path)))

print(f"Project directory name is: {proj_dir_name}")

from data_directories import data_directories
from src.utils.display import printdf
from src.utils.standardise_column_names import standardise_column_names
from src.utils.dynamic_import_spreadsheet_into_sqlite import process_spreadsheet_into_sqlite


PATH_TO_SQLITE_DB = data_directories["database_dir"] + "/data_storage.sqlite"

GOLD_PRICE_API = "https://freegoldapi.com/data/latest.json"

#====================================#
# Get Required Raw Data              #
#====================================#
def get_gold_price_data():
    response = httpx.get(GOLD_PRICE_API)
    return response.json()


gold_df = pd.DataFrame(get_gold_price_data())
printdf(gold_df)
raw_data_path_for_csv = data_directories["raw_data_dir"] + "/gold_price_data.csv"
gold_df.to_csv(realpath(expanduser(raw_data_path_for_csv)), index=False)

gold_price_data = pd.read_csv(raw_data_path_for_csv)
gold_price_data = standardise_column_names(gold_price_data)

bitcoin_price_data = pd.read_excel(data_directories["raw_data_dir"] + "/btc-usd-max.xls")
bitcoin_price_data = standardise_column_names(bitcoin_price_data)

col_names = pd.read_excel(data_directories["raw_data_dir"] + "/CMO-Historical-Data-Annual.xlsx", sheet_name="Annual Prices (Nominal)",).columns
print(col_names)

world_bank_commodity_prices_data = pd.read_excel(data_directories["raw_data_dir"] + "/CMO-Historical-Data-Annual.xlsx", sheet_name="Annual Prices (Real)", na_values=["...", "…"], header=[6,7])

world_bank_commodity_prices_data.drop(0, axis=0, inplace=True)
world_bank_commodity_prices_data.columns = world_bank_commodity_prices_data.columns.map("_".join)

world_bank_commodity_prices_data.info()
world_bank_commodity_prices_data.columns

world_bank_commodity_prices_data.columns = world_bank_commodity_prices_data.columns.str.replace("$", "usd").str.replace("¢", "cent").str.lower().str.replace("meter", "metre").str.replace(" ", "_").str.replace("/", "_per_").str.replace("%", "pct").str.replace("(", "").str.replace(")", "").str.replace(",", "").str.replace(".", "").str.replace(r"\*+", "_", regex=True).str.replace(r"_+", "_", regex=True).str.replace("__", "_").str.replace("=", "_equal_", regex=False).str.strip("_")

world_bank_commodity_prices_data.rename(columns={"unnamed:_0_level_0_unnamed:_0_level_1": "year"}, inplace=True)

world_bank_commodity_prices_data["year"] = pd.to_numeric(world_bank_commodity_prices_data["year"], downcast="integer")

world_bank_commodity_prices_data.info()
printdf(world_bank_commodity_prices_data)

# Using only a subset of columns since the original 4120 could not be fitted into an SQLite database programmatically
abridged_healthcare_spending_data_buf = pd.read_excel(data_directories["raw_data_dir"] + "/GHED-data.xlsx",)
abridged_healthcare_spending_data_buf = standardise_column_names(abridged_healthcare_spending_data_buf)

abridged_healthcare_spending_data = abridged_healthcare_spending_data_buf.iloc[:, np.r_[0:64, 452:462, 696:712, 1418:1434, 4117:4120]]

print(abridged_healthcare_spending_data_buf.columns[0])
print(abridged_healthcare_spending_data_buf.columns[63])
print(abridged_healthcare_spending_data_buf.columns[452])


abridged_healthcare_spending_metadata = pd.read_excel(data_directories["raw_data_dir"] + "/GHED-data.xlsx", sheet_name="Codebook")
abridged_healthcare_spending_metadata = standardise_column_names(abridged_healthcare_spending_metadata)

#===============================================#
# Preprocess Raw Data into Intermediate Storage #
#===============================================#

gold_price_data.to_excel(data_directories["interim_data_dir"] + "/gold_price_data.xlsx", index=False)
bitcoin_price_data.to_excel(data_directories["interim_data_dir"] + "/bitcoin_price_data.xlsx", index=False)
world_bank_commodity_prices_data.to_excel(data_directories["interim_data_dir"] + "/world_bank_commodity_prices_data.xlsx", index=False)
abridged_healthcare_spending_data.to_excel(data_directories["interim_data_dir"] + "/abridged_healthcare_spending_data.xlsx", index=False)
abridged_healthcare_spending_metadata.to_excel(data_directories["interim_data_dir"] + "/abridged_healthcare_spending_metadata.xlsx", index=False)


process_spreadsheet_into_sqlite(data_directories["interim_data_dir"] + "/gold_price_data.xlsx", None, PATH_TO_SQLITE_DB)
process_spreadsheet_into_sqlite(data_directories["interim_data_dir"] + "/bitcoin_price_data.xlsx", None, PATH_TO_SQLITE_DB)
process_spreadsheet_into_sqlite(data_directories["interim_data_dir"] + "/world_bank_commodity_prices_data.xlsx", None, PATH_TO_SQLITE_DB)
process_spreadsheet_into_sqlite(data_directories["interim_data_dir"] + "/abridged_healthcare_spending_data.xlsx", None, PATH_TO_SQLITE_DB)
process_spreadsheet_into_sqlite(data_directories["interim_data_dir"] + "/abridged_healthcare_spending_metadata.xlsx", None, PATH_TO_SQLITE_DB)

