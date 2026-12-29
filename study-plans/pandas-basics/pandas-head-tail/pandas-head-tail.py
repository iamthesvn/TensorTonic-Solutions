import pandas as pd

def head_tail(data: dict, n: int) -> dict:
    """
    Returns head and tail as dictionaries mapping columns to value lists.
    """
    df = pd.DataFrame(data)
    newdf = {"head": df.head(n).to_dict(orient="list"), "tail": df.tail(n).to_dict(orient="list")}
    return newdf
