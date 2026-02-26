from pathlib import Path
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"


FILES = {
    "results": DATA_DIR / "results.csv",
    "drivers": DATA_DIR / "drivers.csv",
    "constructors": DATA_DIR / "constructors.csv",
    "races": DATA_DIR / "races.csv",
}


CURRENT_SEASON =  2024
MCLAREN_ID = 1
TOP_N_DRIVERS = 10

CONSOLE_WITH = 100