import logging
import pandas as pd
from src.config import FILES

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


class DataLoader:
    def __init__(self):
        self._cache: dict[str, pd.DataFrame] = {}

    def load(self, name: str) -> pd.DataFrame:
        if name in self._cache:
            logger.info(f"Cache hit: {name}")
            return self._cache[name]

        if name not in FILES:
            raise KeyError(f"Unknown dataset: '{name}'")

        path = FILES[name]

        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        logger.info(f"Loading {name} from {path}")
        df = pd.read_csv(path)
        self._cache[name] = df
        return df

    def load_all(self) -> dict[str, pd.DataFrame]:
        return {name: self.load(name) for name in FILES}
