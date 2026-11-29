
import time
import csv
import os
from datetime import datetime
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

websites = [
    "https://www.google.com",
    "https://github.com",
    "https://www.iberia.com",
    "https://www.microsoft.com",
    "https://www.amazon.in"
]

LOG_FILE = "monitoring_history.csv"


def save_result(url, status, status_code, response_time, error):
    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Website",
                "Status",
                "Status Code",
                "Response Time (ms)",
                "Error"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            url,
            status,
            status_code,
            response_time,
            error
        ])


def check_website(url):
    start_time = time.perf_counter()

    status_code = ""
    error_message = ""

    try:
        with urlopen(url, timeout=5) as response:
            status_code = response.status

    except HTTPError as error:
        status_code = error.code
        error_message = str(error.reason)

    except URLError as error:
        error_message = str(error.reason)

    response_time = round((time.perf_counter() - start_time) * 1000)

    if not status_code:
        status = "DOWN"
    elif status_code < 400:
        status = "UP"
    elif status_code < 500:
        status = "WARNING"
    else:
        status = "DOWN"

    print(url, status, status_code, response_time, "ms")

    save_result(
        url,
        status,
        status_code,
        response_time,
        error_message
    )


print("===== LIVE WEBSITE MONITOR =====")

for website in websites:
    check_website(website)

print("\nMonitoring results saved to", LOG_FILE)
