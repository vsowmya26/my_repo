# # Task 1: Production monitoring decorator
# def log_execution(func):
# # Task 2 – Decorators with function arguments
#     def wrapper(*args, **kwargs):
#         print("Starting server health check")
#         func(*args, **kwargs)
#         print("Server health check completed")
#     return wrapper

# @log_execution
# def check_server(server_name, environment):
#     print(f"Checking production server health: {server_name} in {environment}")

# # check_server("web-01")

# # check_server(server_name="db-01")

# check_server("app-01", environment="Production")



# Part 2 – functools.wraps
# def log_execution(func):
#     def wrapper(*args, **kwargs):
#         print("Starting monitoring")
#         return func(*args, **kwargs)
#     return wrapper


# @log_execution
# def check_server(server_name):
#     """Checks the health of a production server."""
#     print(f"Checking {server_name}")

# print(check_server.__name__)
# print(check_server.__doc__)

# # with functool
# from functools import wraps

# def log_execution(func):

#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print("Starting monitoring")
#         return func(*args, **kwargs)

#     return wrapper

# Part 3 – Generators in Python
# def server_generator():
#     yield "web-01"
#     yield "web-02"
#     yield "db-01"
#     yield "app-01"


# servers = server_generator()
# print(next(servers))
# print(next(servers))
# for server in servers:
#     print(server)

# Part 4 – Real-world SRE application
# Task 4 – Production log generator

# logs = [
#     "INFO - Application started",
#     "ERROR - Database connection failed",
#     "WARNING - High CPU utilization",
#     "ERROR - Payment service unavailable",
#     "INFO - Health check successful"
# ]
# def error_log_generator(logs):
#     for log in logs:
#         if "ERROR" in log:
#             yield log

# for log in error_log_generator(logs):
#     print(log)


# def server_generator():
#     yield "web-01"
#     yield "db-01"

# servers = server_generator()

# for server in servers:
#     print(server)

# print("Second iteration")

# for server in servers:
#     print(server)

# Scenario: Production log monitoring
from functools import wraps
logs = [
    "INFO - Application started",
    "ERROR - Database connection failed",
    "WARNING - High CPU utilization",
    "ERROR - Payment service unavailable",
    "INFO - Health check successful"
] 

def error_log_generator(logs):
    for log in logs:
        if "ERROR" in log:
            yield log



def log_execution(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting production log monitoring")
        try:
            result = func(*args, **kwargs) 
            return result
        finally:
            print("Production log monitoring completed")
       
        
    return wrapper 

@log_execution
def monitor_errors(logs):
    for log in error_log_generator(logs):
        print(log)
    

monitor_errors(logs)

