import argparse
import logging
from src.data_loader import DataLoader
from src.data_cleaner import DataCleaner
from src.analyzers.driver_analyzer import DriverAnalyzer
from src.analyzers.team_analyzer import TeamAnalyzer
from src.display.formatter import Formatter
from src.display.charts import plot_top_winners, plot_team_evolution, plot_head_to_head

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def build_analyzers(data: dict):
    driver_analyzer = DriverAnalyzer(
        results=data["results"],
        drivers=data["drivers"],
        races=data["races"],
    )
    team_analyzer = TeamAnalyzer(
        results=data["results"],
        constructors=data["constructors"],
        races=data["races"],
    )
    return driver_analyzer, team_analyzer


def load_data() -> dict:
    logger.info("Loading data...")
    raw_data = DataLoader().load_all()
    logger.info("Cleaning data...")
    return DataCleaner().clean_all(raw_data)


def run_all(driver_analyzer, team_analyzer, formatter):
    top10 = driver_analyzer.top_winners(10)
    formatter.print_top_winners(top10)
    plot_top_winners(top10)

    h2h = driver_analyzer.head_to_head("Piastri", "Norris", 2024)
    for stats in h2h.values():
        formatter.print_driver_stats(stats)
    plot_head_to_head(h2h["Piastri"], h2h["Norris"])

    mclaren = team_analyzer.team_points_per_season("McLaren")
    formatter.print_team_evolution(mclaren, "McLaren")
    plot_team_evolution(mclaren, "McLaren")


def main():
    parser = argparse.ArgumentParser(description="F1 Data Analyzer")
    parser.add_argument("--analysis", choices=["all", "top10", "h2h", "team"], default="all")
    parser.add_argument("--driver1", type=str, default="Piastri")
    parser.add_argument("--driver2", type=str, default="Norris")
    parser.add_argument("--team", type=str, default="McLaren")
    parser.add_argument("--year", type=int, default=2024)
    parser.add_argument("--no-charts", action="store_true")
    args = parser.parse_args()

    formatter = Formatter()
    data = load_data()
    driver_analyzer, team_analyzer = build_analyzers(data)

    if args.analysis == "all":
        run_all(driver_analyzer, team_analyzer, formatter)

    elif args.analysis == "top10":
        top10 = driver_analyzer.top_winners(10)
        formatter.print_top_winners(top10)
        if not args.no_charts:
            plot_top_winners(top10)

    elif args.analysis == "h2h":
        h2h = driver_analyzer.head_to_head(args.driver1, args.driver2, args.year)
        for stats in h2h.values():
            formatter.print_driver_stats(stats)
        if not args.no_charts:
            plot_head_to_head(h2h[args.driver1], h2h[args.driver2])

    elif args.analysis == "team":
        df = team_analyzer.team_points_per_season(args.team)
        formatter.print_team_evolution(df, args.team)
        if not args.no_charts:
            plot_team_evolution(df, args.team)


if __name__ == "__main__":
    main()
