import logging
from src.data_loader import DataLoader
from src.data_cleaner import DataCleaner
from src.analyzers.driver_analyzer import DriverAnalyzer
from src.analyzers.team_analyzer import TeamAnalyzer
from src.display.formatter import Formatter

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def main():
    formatter = Formatter()

    logger.info("Loading data...")
    loader = DataLoader()
    raw_data = loader.load_all()

    logger.info("Cleaning data...")
    cleaner = DataCleaner()
    data = cleaner.clean_all(raw_data)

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

    top10 = driver_analyzer.top_winners(10)
    formatter.print_top_winners(top10)

    h2h = driver_analyzer.head_to_head("Piastri", "Norris", 2024)
    for stats in h2h.values():
        formatter.print_driver_stats(stats)

    mclaren = team_analyzer.team_points_per_season("McLaren")
    formatter.print_team_evolution(mclaren, "McLaren")

    best = team_analyzer.best_seasons("McLaren", 5)
    formatter.print_team_evolution(best, "McLaren - Top 5 Seasons")


if __name__ == "__main__":
    main()
