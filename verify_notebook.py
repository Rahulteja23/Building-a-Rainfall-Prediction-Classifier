"""Execute the course notebook in a fresh Python kernel without changing the original."""

from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent
CHECKS = """
# Compare to the original CSV, independently of the notebook's renaming.
source = pd.read_csv("weather.csv" if Path("weather.csv").is_file() else url)
pd.testing.assert_series_equal(y, source.loc[y.index, "RainTomorrow"], check_names=False)
pd.testing.assert_series_equal(X["RainYesterday"], source.loc[X.index, "RainToday"], check_names=False)
assert "Season" in X and {"RainToday", "RainTomorrow"}.isdisjoint(X.columns)
assert (len(y_train), len(y_test), int(y_test.eq("Yes").sum())) == (6045, 1512, 358)
assert y_train.index.intersection(y_test.index).empty
assert X_train.index.equals(y_train.index) and X_test.index.equals(y_test.index)
for predictions in (rf_predictions, y_pred):
    assert len(predictions) == len(y_test)
    assert set(predictions) == {"Yes", "No"}
    assert accuracy_score(y_test, predictions) > y_test.eq("No").mean()
"""


def main():
    notebook = nbformat.read(ROOT / "FinalProject_AUSWeather.ipynb", as_version=4)
    notebook.cells.append(nbformat.v4.new_code_cell(CHECKS))
    client = NotebookClient(notebook, kernel_name="python3", timeout=600)
    client.execute(cwd=str(ROOT))
    print("All notebook cells, next-day targets, split and baseline checks passed.")


if __name__ == "__main__":
    main()
