
# Data Pipeline Project: Booking.com

This project demonstrates a complete data pipeline where we scrape data from a dynamic website, clean the collected data, store it in an SQLite3 database, and automate the entire workflow using Apache Airflow.

## Table of Contents
- [Project Overview](#project-overview)
- [Website Selection](#website-selection)
- [How to Run the Scraper](#how-to-run-the-scraper)
- [How to Run Apache Airflow](#how-to-run-apache-airflow)
- [Expected Output](#expected-output)
- [Project Structure](#project-structure)
- [Dependencies](#dependencies)

## Project Overview
This project consists of four main stages:
1. **Scraping Data**: We use Selenium to scrape hotel data (names and prices) from **Booking.com**, a dynamic website that uses JavaScript to render content.
2. **Cleaning and Preprocessing**: We clean the scraped data by removing duplicates, handling missing values, normalizing text fields, and converting data types (e.g., converting prices to numeric).
3. **Storing Data in SQLite3**: We store the cleaned data in an SQLite3 database for easy querying and further analysis.
4. **Automation with Apache Airflow**: The entire process is automated using Apache Airflow, ensuring that the data pipeline runs daily and handles retries in case of failure.

## Website Selection
The website selected for this project is **Booking.com** ([Booking.com](https://www.booking.com/index.ru.html)). We scrape hotel information, including names and prices, from dynamically rendered pages.

### Key Features of the Website:
- **Dynamic Content**: The website loads data dynamically via JavaScript (infinite scroll, AJAX calls).
- **Interactive Elements**: Filters, dates, and pagination elements interact with the site, influencing the data loading process.

**Note**: Ensure that your scraping respects the website’s **terms of service**.

## How to Run the Scraper
### Prerequisites:
1. **Python 3.x** installed.
2. **Chrome WebDriver** (for Selenium) installed. You can install it automatically using `webdriver-manager`.
3. **Required Python Packages** listed in `requirements.txt`.

### Installation:
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/data-pipeline-project.git
   cd data-pipeline-project
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the scraper (`scraper.py`) to collect hotel data:
   ```bash
   python src/scraper.py
   ```

   This will extract hotel names and prices from the dynamic Booking.com page.

### Scraping Logic:
- We use **Selenium** to open the page, handle dynamic elements (like infinite scroll), and extract the hotel name and price information.

## How to Run Apache Airflow
Apache Airflow is used to automate the entire workflow. Here are the steps to run Airflow DAG:

### Setting up Apache Airflow:
1. Install Apache Airflow:
   ```bash
   pip install apache-airflow
   ```

2. Initialize the Airflow database:
   ```bash
   airflow db init
   ```

3. Start the Airflow web server:
   ```bash
   airflow webserver --port 8080
   ```

4. Start the Airflow scheduler:
   ```bash
   airflow scheduler
   ```

### DAG Execution:
- The DAG (`airflow_dag.py`) runs the following tasks:
  - **scrape_data**: Scrapes data from the website.
  - **clean_data**: Cleans the scraped data.
  - **load_data**: Loads the cleaned data into an SQLite3 database.

- The DAG is scheduled to run **once per day**. You can check the Airflow UI at `http://localhost:8080` to monitor the pipeline execution.

To trigger the DAG manually, you can use:
```bash
airflow dags trigger data_pipeline
```

### DAG Dependencies:
1. **scrape_data** → Scrapes data from the website.
2. **clean_data** → Cleans the scraped data.
3. **load_data** → Loads cleaned data into SQLite3 database.

## Expected Output
1. **Scraped Data**: Hotel names and prices extracted from **Booking.com**.
2. **Cleaned Data**: Data with duplicates removed, missing values handled, and prices converted to numeric format.
3. **SQLite3 Database**: The cleaned data is stored in `data/output.db` with a table schema:

   ```sql
   CREATE TABLE IF NOT EXISTS hotels (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       name TEXT,
       price REAL
   );
   ```

4. **Airflow Logs**: Airflow logs will indicate whether each task (scraping, cleaning, loading) ran successfully or encountered any errors.

## Project Structure
```
project/
│   README.md
│   requirements.txt        # List of Python dependencies
│   airflow_dag.py          # Airflow DAG for automation
├── src/
│   ├── scraper.py          # Scraping logic (using Selenium)
│   ├── cleaner.py          # Data cleaning and preprocessing
│   └── loader.py           # Loading cleaned data into SQLite3
└── data/
    └── output.db           # SQLite3 database storing the cleaned data
```

## Dependencies
The following Python packages are required:
- **selenium**: For web scraping.
- **beautifulsoup4**: For parsing HTML content.
- **pandas**: For data manipulation and cleaning.
- **sqlite3**: For database storage.
- **apache-airflow**: For task automation.

To install dependencies, run:
```bash
pip install -r requirements.txt
```

