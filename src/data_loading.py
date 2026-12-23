from pathlib import Path
import pandas as pd

def load_data(file_path=None):
    if file_path is None:
        file_path = Path(__file__).resolve().parents[1] / "dataset" / "sales.csv"
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}\n"
           
        )
    try:
        return pd.read_csv(file_path)
    except UnicodeDecodeError:
        return pd.read_csv(file_path, encoding="latin-1")
