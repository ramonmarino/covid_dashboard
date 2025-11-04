import pandas as pd
from typing import Protocol
from app.log.logger_config import logger


class DataFetcherInterface(Protocol):
    """Interface protocol for fetching data."""

    def fetch(self) -> pd.DataFrame:
        """Fetch data and return as a DataFrame.

        Returns:
            pd.DataFrame: Fetched data in a DataFrame format.
        """
        ...


class CSVFetcher:
    """Fetcher class to load CSV files as a pandas DataFrame."""

    def __init__(self, csv_file_path: str):
        """Initialize CSVFetcher with the path to the CSV file.

        Args:
            csv_file_path (str): Path to the CSV file to be loaded.
        """
        self.csv_file_path: str = csv_file_path
        logger.info("CSVFetcher initialized with file: %s", csv_file_path)

    def fetch(self) -> pd.DataFrame:
        """Read CSV file and return its contents as a pandas DataFrame.

        Returns:
            pd.DataFrame: Data loaded from the CSV file.

        Raises:
            FileNotFoundError: If the CSV file does not exist at the given path.
            pd.errors.ParserError: If the CSV file cannot be parsed correctly.
        """
        try:
            logger.info("Fetching data from CSV file: %s", self.csv_file_path)
            data_frame: pd.DataFrame = pd.read_csv(self.csv_file_path)
            logger.debug(
                "CSV data loaded successfully with %d records", len(data_frame)
            )
            return data_frame
        except FileNotFoundError as fnf_error:
            logger.error("CSV file not found: %s", self.csv_file_path)
            raise fnf_error
        except pd.errors.ParserError as parse_error:
            logger.error("Error parsing CSV file: %s", self.csv_file_path)
            raise parse_error
        except Exception as error:
            logger.error("Unexpected error fetching CSV data: %s", error)
            raise
