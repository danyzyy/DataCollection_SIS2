from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from src.scraper import scrape_data
from src.cleaner import clean_data
from src.loader import load_data_to_db

def scrape_task():
    return scrape_data()

def clean_task(hotel_data):
    return clean_data(hotel_data)

def load_task(hotel_data_clean):
    load_data_to_db(hotel_data_clean, 'data/output.db')

# Настройка DAG
with DAG('data_pipeline', description='Scrape, Clean, and Load Data',
         schedule_interval='@daily', start_date=datetime(2025, 12, 4), catchup=False) as dag:

    task_scrape = PythonOperator(task_id='scrape_data', python_callable=scrape_task)
    task_clean = PythonOperator(task_id='clean_data', python_callable=clean_task, op_args=[task_scrape.output])
    task_load = PythonOperator(task_id='load_data', python_callable=load_task, op_args=[task_clean.output])

    task_scrape >> task_clean >> task_load
