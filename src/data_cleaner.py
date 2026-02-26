import pandas as pd
import logging

logger = logging.getLogger(__name__)


class DataCleaner:

    def clean_results(self, df: pd.DataFrame) -> pd.DataFrame:
        logger.info("Cleaning results...")
        df = df.copy()
        df["points"] = pd.to_numeric(df["points"], errors="coerce").fillna(0.0)
        df["position"] = pd.to_numeric(df["position"], errors="coerce")
        df["grid"] = pd.to_numeric(df["grid"], errors="coerce")
        df["positionOrder"] = pd.to_numeric(df["positionOrder"], errors="coerce")
        return df

    def clean_drivers(self, df: pd.DataFrame) -> pd.DataFrame:
        logger.info("Cleaning drivers...")
        df = df.copy()
        df["dob"] = pd.to_datetime(df["dob"], errors="coerce")
        df["nationality"] = df["nationality"].fillna("Unknown")
        return df

    def clean_races(self, df: pd.DataFrame) -> pd.DataFrame:
        logger.info("Cleaning races...")
        df = df.copy()
        df["year"] = pd.to_numeric(df["year"], errors="coerce")
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        return df

    def clean_all(self, data: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
        return {
            "results": self.clean_results(data["results"]),
            "drivers": self.clean_drivers(data["drivers"]),
            "constructors": data["constructors"].copy(),
            "races": self.clean_races(data["races"]),
        }
