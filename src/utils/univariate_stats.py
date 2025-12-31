#!/usr/bin/env python3

## Some Constants
##*********************##
LARGE_ROW_COUNT_CUTOFF = 2500
LARGE_ELEMENT_SIZE_CUTOFF = 25000

def univariate_stats(df, show_plots=True, override_hide_plots=False, messages=True):
    """
    Generate descriptive statistics and visualisations for each feature in a DataFrame.

    Author: tunprimus

    This function computes and returns a DataFrame containing a variety of univariate
    statistics for each feature (column) in the input DataFrame `df`. It calculates
    metrics such as the data type, count of non-missing values, number of missing values,
    number of unique values, and mode for all features. For numerical features, it
    additionally calculates minimum, lower boundary of normal (2.5 percentile), first quartile,
    median, third quartile, upper boundary of normal (97.5 percentile), maximum, mean,
    standard deviation, coefficient of variation, quartile coefficient of dispersion, skewness and kurtosis.
    It also creates a histogram for numerical features and a count plot for categorical features.

    Parameters
    ----------
    df: pd.DataFrame
        The DataFrame for which univariate statistics are to be computed.
    show_plots: bool, optional (default=True)
        If True, the function will display histograms and count plots for numerical features.
    override_hide_plots: bool, optional (default=False)
        If True, the function will display histograms and count plots for numerical features even if they are hidden.
    messages: bool, optional (default=True)
        If True, the function will print messages indicating the progress of the analysis.

    Returns
    -------
    pd.DataFrame: A DataFrame where each row corresponds to a feature from the input
      DataFrame and columns contain the calculated statistics.

    Author
    ------
        tunprimus
    """
    import matplotlib.pyplot as plt
    import pandas as pd
    import seaborn as sns
    from matplotlib_inline.backend_inline import set_matplotlib_formats
    set_matplotlib_formats("svg")

    # Avoid below due to bug in Fireducks
    # https://github.com/fireducks-dev/fireducks/issues/45
    # try:
    #     import fireducks.pandas as pd
    # except ImportError:
    #     import pandas as pd

    output_df = pd.DataFrame(
        columns=[
            "feature",
            "type",
            "count",
            "missing",
            "unique",
            "mode",
            "min",
            "lbn_2_5pct",
            "q1",
            "median",
            "q3",
            "ubn_97_5pct",
            "max",
            "mean",
            "std",
            "cv",
            "skew",
            "qcd",
            "kurt",
        ]
    )

    output_df.set_index("feature", inplace=True)

    if ((df.memory_usage(deep=True).sum() > 10_000_000) or (df.shape[0] > LARGE_ROW_COUNT_CUTOFF) or (df.size > LARGE_ELEMENT_SIZE_CUTOFF)) and not override_hide_plots:
        show_plots = False
        print("Dataframe is too large to show plots.")
    for col in df.columns:
        if messages:
            print(f"Currently working on {col} out of `{df.columns}` features for univariate analysis.")
        # Calculate metrics that apply to all columns dtypes
        dtype = df[col].dtype
        count = df[col].count()
        missing = df[col].isna().sum()
        unique = df[col].nunique()
        mode = df[col].mode()[0]
        if pd.api.types.is_numeric_dtype(df[col]):
            # Calculate metrics that apply only to numerical features
            min_ = df[col].min()
            lbn_2_5pct = df[col].quantile(0.025)
            q1 = df[col].quantile(0.25)
            median = df[col].median()
            q3 = df[col].quantile(0.75)
            ubn_97_5pct = df[col].quantile(0.975)
            max_ = df[col].max()
            mean = df[col].mean()
            std = df[col].std()
            cv = std / mean
            skew = df[col].skew()
            qcd = (q3 - q1) / (q3 + q1)
            kurt = df[col].kurt()
            output_df.loc[col] = [
                dtype,
                count,
                missing,
                unique,
                mode,
                min_,
                lbn_2_5pct,
                q1,
                median,
                q3,
                ubn_97_5pct,
                max_,
                mean,
                std,
                cv,
                skew,
                qcd,
                kurt,
            ]
            if show_plots:
                sns.displot(data=df, x=col)
                sns.histplot(data=df, x=col)
                sns.swarmplot(data=df, x=col)
                plt.tight_layout()
                plt.show()
        else:
            output_df.loc[col] = [
                dtype,
                count,
                missing,
                unique,
                mode,
                "--",
                "--",
                "--",
                "--",
                "--",
                "--",
                "--",
                "--",
                "--",
                "--",
                "--",
                "--",
                "--",
            ]
            if show_plots:
                sns.countplot(data=df, x=col)
                plt.tight_layout()
                plt.show()
    if messages:
        print("Univariate analysis completed.")
        print(output_df)
    # Return DataFrame sorted by "missing", "unique", and "skew"
    try:
        return output_df.sort_values(by=["missing", "unique", "skew"], ascending=False)
    except Exception:
        return output_df




