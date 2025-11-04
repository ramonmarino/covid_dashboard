import pandas as pd
from typing import Protocol
from app.log.logger_config import logger


class DataProcessorInterface(Protocol):
    """Protocol for data processors that transform a pandas DataFrame."""

    def process(self, data: pd.DataFrame) -> pd.DataFrame:
        """Process the input DataFrame and return the transformed DataFrame.

        Args:
            data (pd.DataFrame): Raw input data.

        Returns:
            pd.DataFrame: Processed DataFrame.
        """
        ...


class CovidDataProcessor:
    """Processor class for cleaning and formatting COVID-19 data.

    Attributes:
        None
    """

    def process(self, raw_covid_data: pd.DataFrame) -> pd.DataFrame:
        """Process raw COVID-19 data to ensure proper types and fill missing values.

        This method:
        - Selects relevant columns: date, location, total_cases, total_deaths
        - Converts 'date' to datetime
        - Fills missing numeric values with 0
        - Ensures 'total_cases' and 'total_deaths' are integers

        Args:
            raw_covid_data (pd.DataFrame): The raw COVID-19 dataset.

        Returns:
            pd.DataFrame: Cleaned and processed COVID-19 data.

        Raises:
            Exception: Logs any exception that occurs during processing.
        """
        try:
            logger.info("Starting processing of raw COVID-19 data")
            processed_covid_data: pd.DataFrame = raw_covid_data.copy()

            logger.debug("Selecting relevant columns")
            processed_covid_data = processed_covid_data[
                ["date", "location", "total_cases", "total_deaths"]
            ]

            logger.debug("Converting 'date' column to datetime")
            processed_covid_data["date"] = pd.to_datetime(processed_covid_data["date"])

            logger.debug("Filling missing values and converting to integers")
            processed_covid_data["total_cases"] = (
                processed_covid_data["total_cases"].fillna(0).astype(int)
            )
            processed_covid_data["total_deaths"] = (
                processed_covid_data["total_deaths"].fillna(0).astype(int)
            )

            logger.info(
                "Finished processing COVID-19 data, %d records ready",
                len(processed_covid_data),
            )
            return processed_covid_data

        except Exception as error:
            logger.error("Error processing COVID-19 data: %s", error)
            raise
