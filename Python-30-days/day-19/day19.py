# import requests

# url = "https://httpbin.org/status/200"

# response = requests.get(url, timeout=5)

# print(response.status_code)
# print(response.text)

# import requests

# url = "https://httpbin.org/get"

# response = requests.get(url, timeout=5)

# print("Status Code:", response.status_code)
# print("Response Text:", response.text)
# print("Response JSON:", response.json())

# Task - 1 Production Application Health Checker.
# import requests
# import time



# services = [
#     {
#         "name": "web-app",
#         "url": "https://httpbin.org/status/200",
#         "timeout": 5
#     },
#     {
#         "name": "payment-service",
#         "url": "https://httpbin.org/status/503",
#         "timeout": 5
#     },
#     {
#         "name": "user-service",
#         "url": "https://httpbin.org/status/404",
#         "timeout": 5
#     },
#     {
#         "name": "delay-service",
#         "url": "https://httpbin.org/delay/10",
#         "timeout": 2
#     },
#     {
#         "name": "testing-domain",
#         "url": "https://invalid-domain-for-testing.example/",
#         "timeout": 5
#     }
# ]
# print("========== APPLICATION HEALTH REPORT ==========")

# total_service_count = 0

# health_summary = {
#     "HEALTHY": 0,
#     "SLOW": 0,
#     "UNHEALTHY": 0,
#     "FAILED": 0
# }


# for service in services:
#     total_service_count += 1
#     response = None
#     response_time = None
#     error_type = None
#     health = None
#     start_time = time.perf_counter()
#     try:
#         # Task 2: Improve your monitoring report with caclulating response time
#         response = requests.get(service["url"], timeout=service["timeout"])
        

# # Task 3: Resilient API monitoring
#     except requests.exceptions.ConnectionError as  connection_error :
#         error_type = "CONNECTION_ERROR"
#         health = "FAILED"
#         error_message = str(connection_error)

#     except requests.exceptions.Timeout as timeout_error:
#         error_type = "TIMEOUT_ERROR"
#         health = "FAILED"
#         error_message = str(timeout_error)

#     except requests.exceptions.RequestException as request_error:
#         error_type = "REQUEST_ERROR"
#         health = "FAILED"
#         error_message = str(request_error)


#     finally:
#         end_time = time.perf_counter()
#         response_time = (end_time - start_time) * 1000

#     if health == "FAILED" :
#         health_summary[health] += 1
        
        
#     elif response.status_code == 200 and response_time < 500:
#         health = "HEALTHY"
#         health_summary[health] += 1
        

#     elif response.status_code == 200 and response_time >= 500:
#         health = "SLOW"
#         health_summary[health] += 1
        

#     elif response.status_code != 200:
#         health = "UNHEALTHY"
#         health_summary[health] += 1
        

#     if health == "FAILED" :
#         print(f"Service: {service['name']}\nStatus Code: 'N/A'\nResponse Time: {response_time}\nHealth: {error_type}\nError Type: {health}\nError Message: {error_message}\n")
#     else:
#         print(f"Service: {service['name']}\nStatus Code: {response.status_code}\nResponse Time: {response_time}\nHealth: {health}\n")

# if health_summary["HEALTHY"] == total_service_count:
#     overall_status = "HEALTHY"
# else:
#     overall_status = "DEGRADED" 
    
# # Task 4: Production monitoring challenge
# print("========== APPLICATION HEALTH SUMMARY ==========")
# print(f"Total Services Checked: {total_service_count} ")
# print(f"Healthy Services: {health_summary['HEALTHY']}")
# print(f"Slow Services: {health_summary['SLOW']}")
# print(f"Unhealthy  Services: {health_summary['UNHEALTHY']}")
# print(f"Failed  Requests: {health_summary['FAILED']}")
# print(f"Overall Status: {overall_status}")
# print("================================================")

# counted_services = sum(health_summary.values())

# print(f"Counter Validation: {counted_services == total_service_count}")

# Task-5 Application API response inspection
import requests

response = None
error_type = None
error_message = None
response_dict = {}
json_parsed = False
try:
    response = requests.get(url="https://httpbin.org/json", timeout=5)
    response.raise_for_status()
    response_dict = response.json()
    json_parsed = True


except requests.exceptions.ConnectionError as  connection_error :
    error_type = "CONNECTION_ERROR"
    error_message = str(connection_error)

except requests.exceptions.Timeout as timeout_error:
    error_type = "TIMEOUT_ERROR"
    error_message = str(timeout_error)

except requests.exceptions.JSONDecodeError as Json_error:
    error_type = "Json_Response_ERROR"
    error_message = str(Json_error)

except requests.exceptions.RequestException as request_error:
    error_type = "REQUEST_ERROR"
    error_message = str(request_error)



if response is not None and response.status_code == 200 and json_parsed :
    for key in response_dict:
        print(f"HTTP Status: {response.status_code}\nJSON Response: 'Successfully parsed'\nTop level keys:\n- {key}\n{key} details:\n{response_dict[key]}")
else:
    print(f"Request Unsuccessfull:\nError Type: {error_type}\n Error Message: {error_message}")

