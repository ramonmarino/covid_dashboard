import pandas as pd
from app.fetchers.csv_fetcher import DataFetcherInterface
from app.processors.covid_processor import DataProcessorInterface
from app.processors.stats_processor import StatsProcessorInterface
from app.log.logger_config import logger


class DataService:
    """Service class to manage fetching, processing, and computing COVID-19 data."""

    def __init__(
        self,
        data_fetcher: DataFetcherInterface,
        covid_processor: DataProcessorInterface,
        stats_processor: StatsProcessorInterface | None = None,
    ):
        """Initialize DataService with fetcher, processor, and optional stats processor.

        Args:
            data_fetcher (DataFetcherInterface): Instance responsible for fetching raw data.
            covid_processor (DataProcessorInterface): Instance responsible for processing raw data.
            stats_processor (StatsProcessorInterface | None, optional): Instance for computing statistics. Defaults to None.

        Attributes:
            data_fetcher (DataFetcherInterface): Stored fetcher instance.
            covid_processor (DataProcessorInterface): Stored processor instance.
            stats_processor (StatsProcessorInterface | None): Stored stats processor instance.
        """
        self.data_fetcher: DataFetcherInterface = data_fetcher
        self.covid_processor: DataProcessorInterface = covid_processor
        self.stats_processor: StatsProcessorInterface | None = stats_processor
        logger.info(
            "DataService initialized with fetcher: %s, processor: %s, stats_processor: %s",
            data_fetcher.__class__.__name__,
            covid_processor.__class__.__name__,
            stats_processor.__class__.__name__ if stats_processor else "None",
        )

    def get_processed_data(self) -> pd.DataFrame:
        """Fetch raw COVID-19 data and apply processing.

        Returns:
            pd.DataFrame: Processed COVID-19 data.

        Raises:
            Exception: If fetching or processing fails.
        """
        try:
            logger.info("Fetching raw COVID-19 data")
            raw_data: pd.DataFrame = self.data_fetcher.fetch()
            logger.debug("Raw data fetched with %d records", len(raw_data))

            logger.info("Processing raw COVID-19 data")
            processed_data: pd.DataFrame = self.covid_processor.process(raw_data)
            logger.debug("Processed data has %d records", len(processed_data))

            return processed_data

        except Exception as error:
            logger.error("Error in get_processed_data: %s", error)
            raise

    def get_summary_statistics(self) -> pd.DataFrame:
        """Compute summary statistics for the processed COVID-19 data.

        Returns:
            pd.DataFrame: DataFrame containing aggregated statistics. Empty if no stats processor is configured.

        Raises:
            Exception: If statistics computation fails.
        """
        try:
            processed_data: pd.DataFrame = self.get_processed_data()

            if self.stats_processor:
                logger.info("Computing summary statistics")
                summary_statistics: pd.DataFrame = self.stats_processor.compute(
                    processed_data
                )
                logger.debug(
                    "Summary statistics computed with %d records",
                    len(summary_statistics),
                )
                return summary_statistics

            logger.info("No stats processor configured, returning empty DataFrame")
            return pd.DataFrame()

        except Exception as error:
            logger.error("Error in get_summary_statistics: %s", error)
            raise
