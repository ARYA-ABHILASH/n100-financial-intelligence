import pandas as pd

def normalize_year(value):
    """Convert year values to integer."""
    try:
        return int(value)
    except:
        return None


def normalize_ticker(value):
    """Standardize ticker symbols."""
    if pd.isna(value):
        return None
    return str(value).strip().upper()


def clean_column_names(df):
    """Convert column names to lowercase with underscores."""
    df.columns = (
        df.columns.str.strip()
                  .str.lower()
                  .str.replace(" ", "_")
                  .str.replace("-", "_")
    )
    return df


def remove_duplicates(df):
    """Remove duplicate rows."""
    return df.drop_duplicates()


def fill_missing(df):
    """Fill missing values."""
    return df.fillna("N/A")


def convert_numeric(df):
    """Convert numeric-looking columns."""
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
        except:
            pass
    return df