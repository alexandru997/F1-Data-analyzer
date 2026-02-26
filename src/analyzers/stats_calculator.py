import numpy as np
import pandas as pd
import logging

logger = logging.getLogger(__name__)


class StatsCalculator:
    def finish_position_stats(self, positions: pd.Series) -> dict:
        clean = positions.dropna().values
        if len(clean) == 0:
            return {}
        return {
            "mean": round(float(np.mean(clean)), 2),
            "std": round(float(np.std(clean)), 2),
            "best": int(np.min(clean)),
            "worst": int(np.max(clean)),
            "median": round(float(np.median(clean)), 2),
            "p25": round(float(np.percentile(clean, 25)), 2),
            "p75": round(float(np.percentile(clean, 75)), 2),
            "races": len(clean),
        }

    def grid_vs_finish_correlation(self, grid: pd.Series, finish: pd.Series) -> float:
        df = pd.DataFrame({"grid": grid, "finish": finish}).dropna()
        if len(df) < 2:
            return 0.0
        correlation = np.corrcoef(df["grid"].values, df["finish"].values)
        return round(float(correlation[0, 1]), 4)

    def points_per_race(self, points: pd.Series) -> float:
        clean = points.dropna().values
        if len(clean) == 0:
            return 0.0
        return round(float(np.mean(clean)), 2)
