# COVID Dashboard API

A **FastAPI-based API** to provide COVID-19 data and aggregated statistics.  
This project is designed for demonstration purposes in portfolios, showcasing modern Python practices, API development, logging, and clean architecture.

---

## Table of Contents

- [Features](#features)  
- [Project Structure](#project-structure)  
- [Installation](#installation)  
- [Usage](#usage)  
- [API Endpoints](#api-endpoints)  
- [Data](#data)  
- [Logging](#logging)  
- [Contributing](#contributing)  
- [License](#license)  

---

## Features

- REST API built with **FastAPI**  
- Modular structure:
  - `fetchers`: Data fetching from CSV  
  - `processors`: Data cleaning and statistics computation  
  - `services`: Business logic  
  - `log`: Centralized logging  
- Filtering COVID-19 data by country and date range  
- Aggregated statistics: total cases, total deaths, average daily cases/deaths, max daily cases/deaths  
- Logging with **info**, **debug**, and **error** levels  
- Designed with **dependency injection** and **interface-driven development**  

---

## Project Structure

covid_dashboard/
├── app/
│ ├── fetchers/
│ │ ├── csv_fetcher.py
│ │ └── init.py
│ ├── processors/
│ │ ├── covid_processor.py
│ │ ├── stats_processor.py
│ │ └── init.py
│ ├── services/
│ │ ├── data_service.py
│ │ └── init.py
│ ├── log/
│ │ └── logger_config.py
│ ├── data/
│ │ └── sample.csv
│ └── main.py
├── tests/
│ └── init.py
├── requirements.txt
├── .gitignore
└── README.md


---

## Installation

1. Clone the repository:

bash
git clone https://github.com/ramonmarino/covid_dashboard.git
cd covid_dashboard

2. Create a virtual environment and activate it:
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate

 3.Install dependencies:

pip install -r requirements.txt

Run the API:

uvicorn app.main:app --reload


Access the API at:

http://127.0.0.1:8000


Interactive documentation (Swagger UI):

http://127.0.0.1:8000/docs

API Endpoints
1. Get COVID-19 data

GET /covid

Query Parameters:

country (optional) - Filter by country

start_date (optional) - Filter by start date (ISO format)

end_date (optional) - Filter by end date (ISO format)

Example:

GET /covid?country=Brazil&start_date=2025-01-01&end_date=2025-01-10


Response:

[
  {
    "date": "2025-01-01T00:00:00",
    "location": "Brazil",
    "total_cases": 1000,
    "total_deaths": 50
  }
]

2. Get aggregated statistics

GET /covid/stats

Query Parameters: Same as /covid

Response:

[
  {
    "total_cases": 2100,
    "total_deaths": 100,
    "average_daily_cases": 1050,
    "average_daily_deaths": 50,
    "max_daily_cases": 1100,
    "max_daily_deaths": 55
  }
]

Data

Currently using a sample CSV file: app/data/sample.csv

Columns: date, location, total_cases, total_deaths

Can be replaced with real COVID-19 datasets (e.g., from Our World in Data
)

Logging

Logs are configured in app/log/logger_config.py

Outputs:

Console: INFO and above

File (covid_dashboard.log): DEBUG and above

Contributing

Fork the repository

Create a branch: git checkout -b feature/my-feature

Commit your changes: git commit -m "feat: add my feature"

Push to the branch: git push origin feature/my-feature

Open a pull request

License

This project is licensed under the MIT License.
