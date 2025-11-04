import pandas as pd
from typing import Protocol
from app.log.logger_config import logger


class StatsProcessorInterface(Protocol):
    """Protocol for statistics processors that compute aggregated metrics."""

    def compute(self, processed_data: pd.DataFrame) -> pd.DataFrame:
        """Compute aggregated statistics from processed COVID-19 data.

        Args:
            processed_data (pd.DataFrame): Preprocessed COVID-19 DataFrame.

        Returns:
            pd.DataFrame: Aggregated statistics as a single-row DataFrame.
        """
        ...


class StatsProcessor:
    """Processor class to compute summary statistics from COVID-19 data."""

    def compute(self, processed_covid_data: pd.DataFrame) -> pd.DataFrame:
        """Compute aggregated statistics such as sums, averages, and maxima.

        Args:
            processed_covid_data (pd.DataFrame): Preprocessed COVID-19 dataset.

        Returns:
            pd.DataFrame: Single-row DataFrame with aggregated statistics:
                - total_cases
                - total_deaths
                - average_daily_cases
                - average_daily_deaths
                - max_daily_cases
                - max_daily_deaths

        Raises:
            Exception: Logs any error during computation.
        """
        try:
            logger.info("Computing summary statistics for COVID-19 data")
            covid_data_copy: pd.DataFrame = processed_covid_data.copy()

            logger.debug("Calculating totals, averages, and maximums")
            summary_statistics: pd.DataFrame = pd.DataFrame(
                [
                    {
                        "total_cases": covid_data_copy["total_cases"].sum(),
                        "total_deaths": covid_data_copy["total_deaths"].sum(),
                        "average_daily_cases": covid_data_copy["total_cases"].mean(),
                        "average_daily_deaths": covid_data_copy["total_deaths"].mean(),
                        "max_daily_cases": covid_data_copy["total_cases"].max(),
                        "max_daily_deaths": covid_data_copy["total_deaths"].max(),
                    }
                ]
            )

            logger.info(
                "Summary statistics computed successfully for %d records",
                len(covid_data_copy),
            )
            return summary_statistics

        except Exception as error:
            logger.error("Error computing COVID-19 summary statistics: %s", error)
            raise
