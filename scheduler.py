import schedule
import time
from etl_core import run_etl

schedule.every(5).minutes.do(run_etl)

print("ETL scheduler started.")
print("Pipeline scheduled to run every 5 minutes.")

while True:
    schedule.run_pending()
    time.sleep(1)
