import time
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

websites = [
    "https://www.google.com",
    "https://github.com",
    "https://www.iberia.com",
    "https://www.microsoft.com",
    "https://www.amazon.in"
]

def check_website(url):
    start_time = time.time()

    try:
        response = urlopen(url, timeout=5)
        status_code = response.status
        response.close()

    except HTTPError as error:
        status_code = error.code

    except URLError:
        print(url, "FAILED - Website unreachable")
        return

    end_time = time.time()
    response_time = round((end_time - start_time) * 1000)

    if status_code < 400:
        status = "UP"
    elif status_code < 500:
        status = "WARNING"
    else:
        status = "DOWN"

    print(url, status, status_code, response_time, "ms")


print("===== LIVE WEBSITE MONITOR =====")

for website in websites:
    check_website(website)