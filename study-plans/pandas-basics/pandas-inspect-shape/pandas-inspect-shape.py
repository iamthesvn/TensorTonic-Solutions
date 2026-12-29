import pandas as pd

def inspect_dataframe(data: dict) -> dict:
    """
    Returns rows, cols, columns, dtypes, and total_values in a dictionary.
    """
    df = pd.DataFrame(data)
    rows = df.shape[0]
    cols = df.shape[1]
    total_values = (rows*cols)
    column_names = list(df.columns)
    dtypes = df.dtypes.astype(str).to_dict()

    return {"rows": rows, "cols": cols, "columns": column_names, "dtypes": dtypes, "total_values": total_values}
    
    
    
