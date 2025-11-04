from fastapi import Query
from typing import List
from fastapi import FastAPI, Depends
from datetime import datetime

from app.fetchers.csv_fetcher import CSVFetcher
from app.processors.covid_processor import CovidDataProcessor
from app.processors.stats_processor import StatsProcessor
from app.services.data_service import DataService
from app.log.logger_config import logger  # use logger diretamente, sem get_logger

app: FastAPI = FastAPI()


def get_data_service() -> DataService:
    """Initialize the DataService with fetcher, processor, and stats processor.

    Returns:
        DataService: The initialized data service with all dependencies.
    """
    logger.info(
        "Initializing DataService with CSVFetcher, CovidDataProcessor, and StatsProcessor"
    )
    data_fetcher = CSVFetcher("app/data/sample.csv")
    data_processor = CovidDataProcessor()
    stats_processor = StatsProcessor()
    return DataService(data_fetcher, data_processor, stats_processor)


@app.get("/covid")
def read_covid_data(
    country: str | None = Query(None),
    start_date: str | None = Query(None),
    end_date: str | None = Query(None),
    service: DataService = Depends(get_data_service),
) -> List[dict]:
    """Fetch and filter COVID-19 data by country and date range.

    Args:
        country (str | None): Optional country filter.
        start_date (str | None): Optional start date filter in ISO format.
        end_date (str | None): Optional end date filter in ISO format.
        service (DataService): Injected DataService instance.

    Returns:
        List[dict]: List of filtered COVID-19 records.
    """
    try:
        logger.info("Fetching processed COVID data")
        processed_data = service.get_processed_data()

        if country:
            logger.debug("Filtering data for country: %s", country)
            processed_data = processed_data[processed_data["location"] == country]

        if start_date:
            start = datetime.fromisoformat(start_date)
            logger.debug("Filtering data from start date: %s", start)
            processed_data = processed_data[processed_data["date"] >= start]

        if end_date:
            end = datetime.fromisoformat(end_date)
            logger.debug("Filtering data until end date: %s", end)
            processed_data = processed_data[processed_data["date"] <= end]

        logger.info("Returning %d records for /covid endpoint", len(processed_data))
        return processed_data.to_dict(orient="records")

    except Exception as error:
        logger.error("Error in read_covid_data: %s", error)
        raise


@app.get("/covid/stats")
def read_covid_statistics(
    country: str | None = Query(None),
    start_date: str | None = Query(None),
    end_date: str | None = Query(None),
    service: DataService = Depends(get_data_service),
) -> List[dict]:
    """Compute and return COVID-19 aggregated statistics.

    Args:
        country (str | None): Optional country filter.
        start_date (str | None): Optional start date filter in ISO format.
        end_date (str | None): Optional end date filter in ISO format.
        service (DataService): Injected DataService instance.

    Returns:
        List[dict]: List of COVID-19 aggregated statistics.
    """
    try:
        logger.info("Fetching processed COVID data for statistics")
        processed_data = service.get_processed_data()

        if country:
            logger.debug("Filtering statistics for country: %s", country)
            processed_data = processed_data[processed_data["location"] == country]

        if start_date:
            start = datetime.fromisoformat(start_date)
            logger.debug("Filtering statistics from start date: %s", start)
            processed_data = processed_data[processed_data["date"] >= start]

        if end_date:
            end = datetime.fromisoformat(end_date)
            logger.debug("Filtering statistics until end date: %s", end)
            processed_data = processed_data[processed_data["date"] <= end]

        summary_statistics = service.stats_processor.compute(processed_data)
        logger.info(
            "Returning aggregated statistics with %d records", len(summary_statistics)
        )
        return summary_statistics.to_dict(orient="records")

    except Exception as error:
        logger.error("Error in read_covid_statistics: %s", error)
        raise
