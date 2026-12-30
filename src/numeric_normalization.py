import pandas as pd


def normalize_numeric(values):
    """Parse numeric text with optional correctly grouped thousands commas.

    Strings such as ``1,234.50`` and ``-12`` are accepted. Malformed comma
    placement (for example ``12,34`` or ``1,,000``) is returned as missing
    instead of being silently repaired.
    """
    text = values.astype("string").str.strip()
    valid_format = text.str.fullmatch(
        r"[+-]?(?:(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d*)?|\.\d+)"
    ).fillna(False)
    return pd.to_numeric(
        text.where(valid_format).str.replace(",", "", regex=False),
        errors="coerce"
    )
