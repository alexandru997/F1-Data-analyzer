import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)


class TeamAnalyzer:

    def __init__(self, results: pd.DataFrame, constructors: pd.DataFrame, races: pd.DataFrame):
        self.results = results
        self.constructors = constructors
        self.races = races

    def _get_constructor_id(self, name: str) -> int:
        match = self.constructors[
            self.constructors["name"].str.lower().str.contains(name.lower())
        ]
        if match.empty:
            raise ValueError(f"Constructor not found: {name}")
        return int(match.iloc[0]["constructorId"])

    def team_points_per_season(self, name: str) -> pd.DataFrame:
        constructor_id = self._get_constructor_id(name)
        team_results = self.results[self.results["constructorId"] == constructor_id]
        merged = team_results.merge(self.races[["raceId", "year"]], on="raceId")
        season_points = (
            merged.groupby("year")["points"]
            .sum()
            .reset_index()
            .rename(columns={"points": "total_points"})
            .sort_values("year")
        )
        season_points["moving_avg"] = (
            season_points["total_points"]
            .rolling(window=3, min_periods=1)
            .mean()
            .round(1)
        )
        return season_points

    def best_seasons(self, name: str, n: int = 5) -> pd.DataFrame:
        df = self.team_points_per_season(name)
        return df.sort_values("total_points", ascending=False).head(n).reset_index(drop=True)
