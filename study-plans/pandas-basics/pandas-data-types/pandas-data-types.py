import pandas as pd

def data_types_overview(data: dict) -> dict:
    """
    Returns a dictionary with dtypes, type_counts, and num_columns.
    """
    df = pd.DataFrame(data)
    dtypes = df.dtypes.astype(str).to_dict()
    value_counts = df.dtypes.astype(str).value_counts().astype(int).to_dict()
    num_columns = len(df.columns)

    return {"dtypes": dtypes, "type_counts": value_counts, "num_columns": num_columns}

