import pandas as pd
from pathlib import Path

def load_table(path: Path) -> pd.DataFrame:
    if path.suffix == '.csv': return pd.read_csv(path)
    return pd.read_excel(path)
