# Global Health Expenditure in US Dollars, Gold and Bitcoin

<div class='tableauPlaceholder' id='viz1767184644686' style='position: relative'><noscript><a href='#'><img alt='Dashboard-GDP_Gold_BTC_Govt_Spending_Trend ' src='https:&#47;&#47;public.tableau.com&#47;static&#47;images&#47;Gl&#47;Global-Health-Expenditure-in-USD-Gold-BTC&#47;Dashboard1&#47;1_rss.png' style='border: none' /></a></noscript><object class='tableauViz'  style='display:none;'><param name='host_url' value='https%3A%2F%2Fpublic.tableau.com%2F' /> <param name='embed_code_version' value='3' /> <param name='site_root' value='' /><param name='name' value='Global-Health-Expenditure-in-USD-Gold-BTC&#47;Dashboard1' /><param name='tabs' value='no' /><param name='toolbar' value='yes' /><param name='static_image' value='https:&#47;&#47;public.tableau.com&#47;static&#47;images&#47;Gl&#47;Global-Health-Expenditure-in-USD-Gold-BTC&#47;Dashboard1&#47;1.png' /> <param name='animate_transition' value='yes' /><param name='display_static_image' value='yes' /><param name='display_spinner' value='yes' /><param name='display_overlay' value='yes' /><param name='display_count' value='yes' /><param name='language' value='en-GB' /></object></div>                <script type='text/javascript'>                    var divElement = document.getElementById('viz1767184644686');                    var vizElement = divElement.getElementsByTagName('object')[0];                    if ( divElement.offsetWidth > 800 ) { vizElement.style.width='1000px';vizElement.style.height='827px';} else if ( divElement.offsetWidth > 500 ) { vizElement.style.width='1000px';vizElement.style.height='827px';} else { vizElement.style.width='100%';vizElement.style.height='927px';}                     var scriptElement = document.createElement('script');                    scriptElement.src = 'https://public.tableau.com/javascripts/api/viz_v1.js';                    vizElement.parentNode.insertBefore(scriptElement, vizElement);                </script>


## Problem

While increasing amount of funds is being spent on healthcare, health facilities executives face increased difficulties in purchasing medical goods and services. This is also associated with worsening health outcomes over the last decade.

Healthcare costs are largely dependent on personnel, equipment and consumables costs. All these factors are also dependent on the prices of commodities, energy and logistics.

It is hypothesised that the continuous counterfeiting of currencies by central banks under the guise of `quantitative easing` reduces the purchasing power of currencies worldwide. Alas, commodities production and extraction are dependent on time and energy - resulting in the need of more units of currencies to buy the needed raw materials and energy to make medical goods.

However, gold and Bitcoin cannot be counterfeited by central banks with current technologies. Both are able to store values over time and can be used as a means of measuring the real worth of healthcare spendings over time.

## Analysis

Gold prices were retrieved from [https://freegoldapi.com](https://freegoldapi.com/data/latest.json) API.

Global Health Expenditure Data (GHED) retrieved from [WHO GHED link](https://apps.who.int/nha/database/Home/IndicatorsDownload/en).

Historical Bitcoin price data retrieved from [historical BTC price link](https://raw.githubusercontent.com/TJ-HOU/Crypto/refs/heads/master/btc-usd-max.xls).

The World Bank Commodities Price list `pink sheet` was obtained from [CMO-Historical-Data-Annual.xlsx](https://thedocs.worldbank.org/en/doc/18675f1d1639c7a34d463f59263ba0a2-0050012025/related/CMO-Historical-Data-Annual.xlsx).

The data were then cleaned, preprocessed and stored inside SQLite database.

Each annual amount spent by category was divided by the year's average gold and Bitcoin prices.

## Insight(s)

### 1. Reducing Economical Performance

Globally, the world's economic engine has been slowing down over the last decade; growth has flatlined in most regions of the world.

![GDP-gold-BTC-govt_spending-trends](./reports/figures/GDP-gold-BTC-govt_spending-trends.png)

### 2. Declining Current Health Spending Per Capital

Across the world, the amount spent on healthcare is reducing both nominally and in real terms.

![current-health-expenditure-per-capital](./reports/figures/current-health-expenditure-per-capital.png)

### 3. High Out-of-Pocket Spending on Health in Europe and the Americas

The current high standard of care enjoyed in the the First World countries of Europe and the Americas is partly sustained by high out-of-pocket spending for healthcare despite the presence of socialised medical payment plans (`health insurance`) in most of these countries

![oop-n-domestic-pvt-health-spending](./reports/figures/oop-n-domestic-pvt-health-spending.png)

## Recommendation(s) ± ROI projections

### 1. Long-lasting Purchases

- Increase focus on buying long-lasting medical equipment and other capital goods to protect from the depreciation that occurs from currency debasement.

- Enter into long-term contracts with vendors supplying critical consumables like imaging contrast agents and radionuclides.

- Negotiating long-term lease of properties and other medical goods that cannot be bought outright.

### 2. Long-lasting Value Retention

- Retain certain percentage of operational funds in gold or Bitcoin to protect against erosion of value.

- Invest part of profit and cash into gold and Bitcoin assets to hedge against currency devaluation and debasement.


Dashboard can be accessed at [Tableau Dashboard](https://public.tableau.com/views/Global-Health-Expenditure-in-USD-Gold-BTC/Dashboard1?:language=en-GB&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)


## Technology Stack

### 1. Language and Frameworks

- Python
- SQL
- Pandas
- NumPy
- Statsmodels

### 2. Visualisation

- Tableau
- PygWalker
- Seaborn
- Matplotlib
- Ydata Profiling

### 3. Data Storage

- SQLite
- Excel
- Parquet

## Folder Structure

```tree
.
├── business_problems_R_n_D
│   ├── business-problems.md
│   └── data-documentation.md
├── data
│   ├── 00-raw
│   │   ├── btc-usd-max.xls
│   │   ├── CMO-Historical-Data-Annual-orig.xlsx
│   │   ├── CMO-Historical-Data-Annual.xlsx
│   │   ├── GHED-data.xlsx
│   │   └── gold_price_data.csv
│   ├── 01-interim
│   │   ├── abridged_healthcare_spending_data.xlsx
│   │   ├── abridged_healthcare_spending_metadata.xlsx
│   │   ├── bitcoin_price_data.xlsx
│   │   ├── ghed-in-gold-btc.parquet
│   │   ├── ghed-in-gold-btc.xlsx
│   │   ├── ghed-with-gold-btc.parquet
│   │   ├── gold_price_data.xlsx
│   │   ├── healthcare_spending_data.xlsx
│   │   ├── world_bank_commodity_prices_data.xlsx
│   │   ├── yearly_bitcoin_price_data.parquet
│   │   └── yearly_gold_price_data.parquet
│   ├── 02-retraining
│   ├── 03-final
│   ├── database
│   │   ├── data_storage.duckdb
│   │   └── data_storage.sqlite
│   ├── external
│   └── README.md
├── Data-Science-Workflow.html
├── Data-Science-Workflow.pdf
├── Data-Science-Workflow.png
├── Data-Science-Workflow.svg
├── Global-Health-Expenditure-in-USD-Gold-BTC_v2024.1.twbx
├── LICENCE
├── Makefile
├── models
├── notebooks
├── README.md
├── references
│   └── folder_structure.txt
├── reports
│   ├── figures
│   │   ├── current-health-expenditure-per-capital.png
│   │   ├── GDP-gold-BTC-govt_spending-trends.png
│   │   └── oop-n-domestic-pvt-health-spending.png
│   ├── Global-Health-Expenditure-in-USD-Gold-BTC.pdf
│   └── Global-Health-Expenditure-in-USD-Gold-BTC.pptx
├── requirements.txt
├── setup.py
└── src
    ├── 01_get_data
    │   ├── data_directories.py
    │   ├── __init__.py
    │   ├── make_dataset.py
    ├── 02_data_processing
    │   └── __init__.py
    ├── 03_eda
    │   ├── data_segmentation.py
    │   ├── dependency_analysis.py
    │   ├── distribution_analysis.py
    │   └── __init__.py
    ├── 04_comprehensive_analysis
    │   ├── comprehensive_analyses.py
    │   └── __init__.py
    ├── config
    │   ├── config.py
    │   ├── __init__.py
    ├── __init__.py
    ├── test
    │   └── __init__.py
    ├── utils
    │   ├── auto_pip_finder.py
    │   ├── bivariate_stats.py
    │   ├── convert_csv_to_sql_insert_statement.py
    │   ├── display.py
    │   ├── dynamic_import_spreadsheet_into_sqlite.py
    │   ├── environment_variables.py
    │   ├── get_db_connection.py
    │   ├── hypothesis_analyses.py
    │   ├── __init__.py
    │   ├── plot_outliers.py
    │   ├── sqlite_mgmt.py
    │   ├── standardise_column_names.py
    │   ├── statistical_analyses.py
    │   ├── time_series_plotting.py
    │   ├── time_transformers.py
    │   ├── timing_function.py
    │   └── univariate_stats.py
    └── visualisation
        ├── __init__.py
        ├── plot_settings.py
        └── visualise.py

```


