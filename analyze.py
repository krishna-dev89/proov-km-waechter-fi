# analyze.py
# Summary: km_since_service (corr 0.40), avg_daily_km (0.25) and load_factor (0.22) separate cars
# that broke down from those that did not: they ran further since service and were worked harder.
# odometer_km and age_years are the same in both groups (corr ~0), so total mileage and age do not
# predict a breakdown here.
#
# The 80% rule only warns you once a car is nearly worn. This ranks cars by breakdown risk so the
# fleet team fixes the risky ones first.

import pandas as pd

FACTORS = ["km_since_service", "avg_daily_km", "load_factor"]


def compare_groups(df: pd.DataFrame) -> pd.DataFrame:
    """Mean per column for cars that broke down vs. not, plus correlation with breakdown."""
    columns = [c for c in df.columns if c not in ("car_id", "broke_down")]
    table = df.groupby("broke_down")[columns].mean().T
    table.columns = ["ok_mean", "broke_mean"]
    table["corr"] = df[columns].corrwith(df["broke_down"])
    return table.sort_values("corr", ascending=False)


def risk_scores(df: pd.DataFrame) -> pd.Series:
    """Risk 0-100: weighted average of each factor's percentile rank (weight = its correlation)."""
    weights = df[FACTORS].corrwith(df["broke_down"])
    ranks = df[FACTORS].rank(pct=True)
    return (ranks * weights).sum(axis=1) / weights.sum() * 100


def load_scored(path: str = "fleet_history.csv") -> pd.DataFrame:
    """Load the fleet history and add a 'risk' column (0-100)."""
    df = pd.read_csv(path)
    df["risk"] = risk_scores(df).round(1)
    return df


def main() -> None:
    """Print the group comparison and the cars ranked by risk."""
    df = load_scored()

    print("Broken down vs. not (mean per column, correlation with breakdown):")
    print(compare_groups(df).round(3))

    print("\nCars ranked by risk, highest first:")
    print(df.sort_values("risk", ascending=False)[["car_id", "risk", *FACTORS, "broke_down"]]
          .to_string(index=False))

    top = df.nlargest(30, "risk")
    print(f"\nOf the 30 highest-risk cars, {top['broke_down'].sum()} actually broke down "
          f"(fleet base rate: {df['broke_down'].mean():.0%}).")


if __name__ == "__main__":
    main()
