# class InvalidMetricError(Exception):
#     pass

# def check_cpu(cpu):

#     if not 0 <= cpu <= 100:
#         raise InvalidMetricError("Invalid CPU utilization")

#     print(f"CPU utilization: {cpu}%")

# try:
#     check_cpu(150)

# except InvalidMetricError as e:
#     print(f"Monitoring error: {e}")

# Task 1 – Your first custom exception
# class ServerConnectionError(Exception):
#     pass

# def check_server_connection(server_name, connected):
#     if connected is True:
#         print(f"Server {server_name} is reachable")
#     else:
#         raise ServerConnectionError(f"Server {server_name} not reachable")

# try:
#     check_server_connection("web-01",True)
#     check_server_connection("db-01", False)

# except ServerConnectionError as e:
#     print(f"Server state:  {e}")


# Task 2: Exception chaining
# class ServerConnectionError(Exception):
#     pass

# def check_server_api():
#     try:
#          raise TimeoutError("API request timed out")
#     except TimeoutError as e:
#          raise ServerConnectionError("Unable to verify server health") from e

# try:
#      check_server_api()
# except ServerConnectionError as e:
#     print(f"Monitoring error: {e}")
#     print(f"Original cause: {e.__cause__}")

# Real API exception chaining

# import requests

# class ServerConnectionError(Exception):
#     pass

# def check_server_api(url):
    
#     try:
#         response = requests.get(url, timeout=2)
#         if response:
#             print("API request Successful")
#     except requests.exceptions.Timeout as e:
#         raise ServerConnectionError("Unable to verify server health")
# try:
#     check_server_api("https://httpbin.org/delay/10")
# except ServerConnectionError as e:
#     print(f"API Error: {e}")
#     print(f"Original cause: {e.__cause__}")

# Task 4: Retry mechanisms
# import time, requests

# def check_api_with_retry(url, max_attempts):
#     for attempt in range(1, max_attempts + 1):
#         print(f"Attempt: {attempt}")
#         try:
#             response = requests.get(url, timeout=2)
#             response.raise_for_status()
#             print("Request Successful")
#             break
#         except requests.exceptions.Timeout as e:
#              print(f"Request failed: {e}")
#              if attempt < max_attempts:
#                 time.sleep(2)
#     else:
#         print("API failed after all retry attempts")

# check_api_with_retry("https://httpbin.org/delay/10",3)
# check_api_with_retry("https://httpbin.org/delay/1",3)

# Task 5: Implement exponential backoff
# import time, requests

# def check_api_with_retry(url, max_attempts):
#     for attempt in range(1, max_attempts + 1):
#         print(f"Attempt: {attempt}")
#         try:
#             response = requests.get(url, timeout=2)
#             response.raise_for_status()
#             print("Request Successful")
#             break
#         except requests.exceptions.Timeout as e:
#              print(f"Request failed: {e}")
#              if attempt < (max_attempts):
#                 waittime = 2 * (2**(attempt -1))
#                 print(f"sleep for {waittime}s and then retry")
#                 time.sleep(waittime)
#     else:
#         print("API failed after all retry attempts")

# check_api_with_retry("https://httpbin.org/delay/10",3)
# check_api_with_retry("https://httpbin.org/delay/1",3)

# Task 7: Implement exponential backoff with jitter
# import time, requests, random

# def check_api_with_retry(url, max_attempts):
#     for attempt in range(1, max_attempts + 1):
#         print(f"Attempt: {attempt}")
#         try:
#             response = requests.get(url, timeout=2)
#             response.raise_for_status()
#             print("Request Successful")
#             break
#         except requests.exceptions.Timeout as e:
#              print(f"Request failed: {e}")
#              if attempt < (max_attempts):
#                 waittime = 2 * (2**(attempt -1))
#                 delay = random.uniform(0, waittime)
#                 print(f"sleep for {delay}s and then retry")
#                 time.sleep(delay)
#     else:
#         print("API failed after all retry attempts")

# check_api_with_retry("https://httpbin.org/delay/10",4)
# check_api_with_retry("https://httpbin.org/delay/1",4)

# Final topic: Graceful failure handling
# - Check each server independently.
# - Use requests.get() with timeout=2.
# - Catch timeout exceptions.
# - Store each server's name and status in a results list.
# - If one server fails, continue checking the others.
# - Print a final report.
# - Overall status should be:
#   - HEALTHY if all servers are healthy.
#   - DEGRADED if at least one server fails.
import requests


servers = [
    {"name": "web-01", "url": "https://httpbin.org/delay/1"},
    {"name": "db-01", "url": "https://httpbin.org/delay/10"},
    {"name": "app-01", "url": "https://httpbin.org/status/200"},
    {"name": "payment-01", "url": "https://httpbin.org/delay/10"}
]


result = []

def monitor_servers(server):
        status = "UNHEALTHY"
        
        try:
            response = requests.get(server['url'], timeout=2)
            if response.status_code == 200:
                status = "HEALTHY"
        except requests.exceptions.Timeout as e:
            status = "UNHEALTHY"
            # print(f"Unable to verify server health for server {server['name']}")

        
        result.append({
             'name': server['name'],
             'status': status
             })
        for item in result:
            print(f"{item['name']} : {item['status']}")
        

for server in servers:  
         monitor_servers(server)

if any(item["status"] == "UNHEALTHY" for item in result) :
            print("Overall server health : DEGRADED")
else:
            print("Overall server health : HEALTHY")





