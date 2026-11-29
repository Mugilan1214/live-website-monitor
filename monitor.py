
import time
import csv
import os
from datetime import datetime
from urllib.request import urlopen
from urllib.error import HTTPError, URLError


# 1. Websites to monitor
websites = [
    "https://www.google.com",
    "https://github.com",
    "https://www.iberia.com",
    "https://www.microsoft.com",
    "https://www.amazon.in",
    "https://www.python.org"
]

LOG_FILE = "monitoring_history.csv"


# 2. Save monitoring results into CSV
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
            status_code if status_code is not None else "",
            response_time,
            error
        ])


# 3. Check individual website
def check_website(url):

    start_time = time.perf_counter()

    # Initialize variables
    status = None
    status_code = None
    error_message = ""

    try:
        with urlopen(url, timeout=5) as response:
            status_code = response.status

    except TimeoutError:
        status = "TIMEOUT"
        error_message = "Request timed out"

    except HTTPError as error:
        status_code = error.code
        error_message = str(error.reason)

    except URLError as error:

        # Check whether the connection error is actually a timeout
        if isinstance(error.reason, TimeoutError):
            status = "TIMEOUT"
            error_message = "Request timed out"
        else:
            status = "DOWN"
            error_message = str(error.reason)

    # Calculate response time
    response_time = round(
        (time.perf_counter() - start_time) * 1000
    )

    # 4. Determine website status
    if status is None:

        if status_code is not None:

            if status_code < 400:
                status = "UP"

            elif status_code < 500:
                status = "WARNING"

            else:
                status = "DOWN"

        else:
            status = "DOWN"

    # 5. Display results
    print(
        url,
        status,
        status_code if status_code is not None else "-",
        response_time,
        "ms"
    )

    # 6. Save results
    save_result(
        url,
        status,
        status_code,
        response_time,
        error_message
    )


# 7. Start monitoring
print("===== LIVE WEBSITE MONITOR =====")

for website in websites:
    check_website(website)

print("\nMonitoring results saved to", LOG_FILE)
