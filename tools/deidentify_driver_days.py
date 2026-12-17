"""Export independent marginal distributions for a13 and v04. Rows have no joint meaning."""
import json
from pathlib import Path
import pandas as pd

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "data/raw/gps"
    dd = pd.read_csv(root / "driver_days.csv")
    fields = ["n_runs", "service_min", "first_start", "last_end"]
    public = pd.DataFrame({c: sorted(dd[c]) for c in fields})
    public.to_csv(root / "driver_days_deidentified.csv", index=False, lineterminator="\n")
    meta = dict(n_driver_days=len(dd), n_drivers=int(dd.driver.nunique()),
                n_calendar_days=int(dd.day.nunique()), first_day=dd.day.min(),
                last_day=dd.day.max(), median_days=float(dd.groupby("driver").day.nunique().median()),
                note="Each column sorted independently. Never join across columns or interpret a row as a shift.")
    (root / "driver_days_deidentified.meta.json").write_text(json.dumps(meta, indent=2)+"\n", encoding="utf8")
