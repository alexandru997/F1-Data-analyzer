import pandas as pd
import logging
from src.analyzers.stats_calculator import StatsCalculator

logger = logging.getLogger(__name__)


class DriverAnalyzer:

    def __init__(self, results: pd.DataFrame, drivers: pd.DataFrame, races: pd.DataFrame):
        self.results = results
        self.drivers = drivers
        self.races = races
        self.stats = StatsCalculator()

    def _get_driver_id(self, surname: str) -> int:
        match = self.drivers[
            self.drivers["surname"].str.lower() == surname.lower()
            ]
        if match.empty:
            raise ValueError(f"Driver not found: {surname}")
        return int(match.iloc[0]["driverId"])

    def _get_season_results(self, year: int) -> pd.DataFrame:
        season_races = self.races[self.races["year"] == year]["raceId"]
        return self.results[self.results["raceId"].isin(season_races)]

    def top_winners(self, n: int = 10) -> pd.DataFrame:
        wins = self.results[self.results["position"] == 1]
        win_counts = wins.groupby("driverId").size().reset_index(name="wins")
        merged = win_counts.merge(self.drivers[["driverId", "forename", "surname"]], on="driverId")
        merged["driver"] = merged["forename"] + " " + merged["surname"]
        return merged[["driver", "wins"]].sort_values("wins", ascending=False).head(n).reset_index(drop=True)

    def driver_season_stats(self, surname: str, year: int) -> dict:
        driver_id = self._get_driver_id(surname)
        season_results = self._get_season_results(year)
        driver_results = season_results[season_results["driverId"] == driver_id]

        if driver_results.empty:
            return {}

        wins = int((driver_results["position"] == 1).sum())
        races = len(driver_results)
        points = float(driver_results["points"].sum())
        pos_stats = self.stats.finish_position_stats(driver_results["positionOrder"])

        return {
            "driver": surname,
            "year": year,
            "races": races,
            "wins": wins,
            "win_rate": round(wins / races * 100, 1),
            "total_points": points,
            "ppr": self.stats.points_per_race(driver_results["points"]),
            **pos_stats,
        }

    def head_to_head(self, surname1: str, surname2: str, year: int) -> dict:
        return {
            surname1: self.driver_season_stats(surname1, year),
            surname2: self.driver_season_stats(surname2, year),
        }
