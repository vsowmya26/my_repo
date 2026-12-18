multithreading doesn't eliminate waiting. Instead, while one thread waits for an API response, other threads can execute their requests. This is what improves overall execution time.

Component	Responsibility
ThreadPoolExecutor	Executes tasks concurrently
max_workers	Controls maximum concurrent workers
submit()	Schedules tasks
as_completed()	Retrieves tasks in completion order
future.result()	Gets the task's return value or raises its exception