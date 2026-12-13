from src.loader import load_dataset
from src.engine import run_engine



df = load_dataset("data.csv")
target = "Scores"
task = "regression"
output = run_engine(df, target, task)
print(output["results"])