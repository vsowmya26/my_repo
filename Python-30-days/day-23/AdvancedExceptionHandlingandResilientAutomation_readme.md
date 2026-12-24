1. Python exception hierarchy.
2. Custom exceptions.
3. Raising exceptions using raise.
4. Exception chaining.
5. Retry mechanisms.
6. Exponential backoff.
7. Graceful failure handling.
8. Building resilient SRE automation.


Normal exception handling	Exception chaining
Catches an exception	Catches an exception and raises another
Handles the original error	Converts it into a higher-level error
Original exception is handled	Original exception is preserved as the cause
Uses except	Uses raise NewError() from e

The key point: Normal exception handling handles an error. Exception chaining explains why a new, higher-level error happened.

1. With from e
raise ServerConnectionError("Health check failed") from e


- Raises the custom ServerConnectionError.
- Preserves the original Timeout exception as its explicit cause.
- Python displays both exceptions in the traceback, showing the relationship between them.
2. Without from e
raise ServerConnectionError("Health check failed")


- Raises the custom ServerConnectionError.
- Does not explicitly link the original timeout as its cause.
- However, Python normally retains the original exception in __context__ when raising the new exception inside an except block.
Important distinction:
Attribute	With from e	Without from e
__cause__	Original exception	None
__context__	Original exception	Original exception
Traceback	Explicit cause relationship	Implicit exception context
So, without from e, the original exception isn't necessarily lost!

One additional production concept: Jitter
In distributed systems, multiple monitoring agents may retry at exactly the same time.

This can create a sudden spike in requests, called a thundering herd problem.

We introduce random variation (jitter) into retry delays to avoid synchronized retries.

For example:
- Agent 1 retries after 3 seconds.
- Agent 2 retries after 4 seconds.
- Agent 3 retries after 5 seconds.
This spreads the traffic.

1. Why should we use custom exceptions instead of raising generic exceptions everywhere?
Custome exception help us to understand the more deatiled reason than generic eceptions

2. What is the difference between raise ServerConnectionError(...) from e and raising it without from e?
from e helps to raise the custome exception and preseves its original cause 
without from e raises custom excption but doesnot explicitly link its original cause

3. Why is exponential backoff better than fixed retry intervals?
exponential backoff helps ingiving more interval in bettwen the retry which allow a service some time to recover by avoid putting more pressure every fixed interval of retry 

4. What problem does jitter solve in distributed systems?
jitter helps in adding some random time in seconds and this can be used to retry the service one after the other so that the services in turn will not put pressure on the server

5. Why should exception handling be placed inside the server-monitoring loop rather than outside it?
Inside loop	Outside loop
Handles each server independently	Handles failures across the entire loop
Continues after an individual failure	Stops the loop when an uncaught exception occurs
All servers get a chance to be checked	Some servers may be skipped
Interview-ready answer:

"We place exception handling inside the monitoring loop so that failures are isolated to individual servers. If one server times out, we catch the exception, record its status, and continue monitoring the remaining servers. This prevents one server failure from interrupting the entire monitoring process."