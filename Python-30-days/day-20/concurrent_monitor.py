import requests, time
from concurrent.futures import ThreadPoolExecutor, as_completed


services = [
    {"name": "web-app", "url": "https://httpbin.org/delay/2"},
    {"name": "payment-service", "url": "https://httpbin.org/delay/2"},
    {"name": "user-service", "url": "https://httpbin.org/delay/2"},
    {"name": "order-service", "url": "https://httpbin.org/delay/2"},
    {"name": "notification-service", "url": "https://httpbin.org/delay/2"}
]

def check_service_seq(service):
    start_time = time.perf_counter()
    response = requests.get(service['url'],timeout=5)
    end_time = time.perf_counter()
    response_time = (end_time - start_time) * 1000
    if response.status_code == 200 :
        status = "HEALTHY"
    else:
        status = "UNHEALTHY"
    monitor_dict = {
        "service": service['name'],
        "status_code": response.status_code, 
        "response_time": f"{response_time:.2f} ms" , 
        "status": status
        }
    return monitor_dict


overall_seq_start_time = time.perf_counter()

monitor_results = []
for service in services:
    result = check_service_seq(service)
    monitor_results.append(result)
    
overall_seq_end_time = time.perf_counter()
Seq_total_execution_time = (overall_seq_end_time - overall_seq_start_time) * 1000
# print(monitor_results)


# Introduce ThreadPoolExecutor



# services = [
#     {"name": "web-app",  "url": "https://httpbin.org/delay/2"},
#     {"name": "payment-service", "url": "https://httpbin.org/delay/2"},
#     {"name": "user-service", "url": "https://httpbin.org/delay/2"},
#     {"name": "order-service", "url": "https://httpbin.org/delay/2"},
#     {"name": "notification-service", "url": "https://httpbin.org/delay/2"}
# ]

def check_service(service):
    start_time = time.perf_counter()
    response = requests.get(service['url'],timeout=5)
    end_time = time.perf_counter()
    response_time = (end_time - start_time) * 1000
    if response.status_code == 200 :
        status = "HEALTHY"
    else:
        status = "UNHEALTHY"
    monitor_dict = {
        "service": service['name'],
        "status_code": response.status_code, 
        "response_time": f"{response_time:.2f} ms" , 
        "status": status
        }
    return monitor_dict


overall_con_start_time = time.perf_counter()

monitor_results = []
futures = []
failed_list = []

with ThreadPoolExecutor(max_workers=5) as executor:
    future_to_service = {}
# Step 1: Submit all service checks
    for service in services:
        # Store each Future object
        
        future = executor.submit(check_service, service)
        futures.append(future)
        future_to_service[future] = service
        pass

 # Step 2: Retrieve results
    
    for future in as_completed(futures):
        # Get the result using future.result()
        # Append it to monitor_results
        
        try:
            result = future.result()
            monitor_results.append(result)
            # print(result)
        except Exception as e:
            service = future_to_service[future]
            failed_list.append({
                "service": service['name'],
                "status_code": None, 
                "response_time": None , 
                "status": "FAILED",
                "error": str(e) 
             }) 
            # print(failed_list)
        

        pass

    

    
overall_con_end_time = time.perf_counter()
con_total_execution_time = (overall_con_end_time - overall_con_start_time) * 1000
# print(monitor_results)
# print(failed_list)
print(f"Overal execution time: {Seq_total_execution_time:.2f} ms")
print(f"Concurrent Overal execution time: {con_total_execution_time:.2f} ms")

speed_up = Seq_total_execution_time/con_total_execution_time
print(f"Speed UP: {speed_up:.2f} ms")
