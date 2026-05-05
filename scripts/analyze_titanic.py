from __future__ import annotations

import json
from pathlib import Path
from zipfile import ZipFile

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATASET_ZIP = ROOT / "Datasets" / "titanic.csv.zip"
OUTPUT_DIR = ROOT / "outputs"


def main() -> None:
    if not DATASET_ZIP.exists():
        raise FileNotFoundError(f"Dataset not found: {DATASET_ZIP}")

    OUTPUT_DIR.mkdir(exist_ok=True)

    with ZipFile(DATASET_ZIP) as zf:
        csv_members = [name for name in zf.namelist() if name.lower().endswith(".csv")]
        if not csv_members:
            raise FileNotFoundError(f"No CSV file found in: {DATASET_ZIP}")
        with zf.open(csv_members[0]) as fh:
            df = pd.read_csv(fh)

    summary = {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "columns_list": df.columns.tolist(),
        "missing_values": {k: int(v) for k, v in df.isna().sum().to_dict().items()},
        "survival_rate": round(float(df["Survived"].mean()), 4),
        "average_age": round(float(df["Age"].dropna().mean()), 2),
        "average_fare": round(float(df["Fare"].dropna().mean()), 2),
    }

    by_sex = (
        df.groupby("Sex", dropna=False)["Survived"]
        .agg(["count", "mean"])
        .rename(columns={"count": "passengers", "mean": "survival_rate"})
        .reset_index()
    )
    by_sex["survival_rate"] = by_sex["survival_rate"].round(4)

    by_class = (
        df.groupby("Pclass", dropna=False)["Survived"]
        .agg(["count", "mean"])
        .rename(columns={"count": "passengers", "mean": "survival_rate"})
        .reset_index()
    )
    by_class["survival_rate"] = by_class["survival_rate"].round(4)

    (OUTPUT_DIR / "titanic_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    by_sex.to_csv(OUTPUT_DIR / "titanic_survival_by_sex.csv", index=False)
    by_class.to_csv(OUTPUT_DIR / "titanic_survival_by_class.csv", index=False)

    print("Titanic analysis complete.")
    print(f"Rows: {summary['rows']}")
    print(f"Columns: {summary['columns']}")
    print(f"Survival rate: {summary['survival_rate']:.2%}")
    print(f"Average age: {summary['average_age']}")
    print(f"Average fare: {summary['average_fare']}")
    print(f"Outputs written to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
