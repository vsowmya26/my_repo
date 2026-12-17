Code	Meaning	Monitoring interpretation
200	OK	Healthy
201	Created	Request succeeded
301/302	Redirect	Check redirect behavior
400	Bad Request	Client-side issue
401/403	Unauthorized/Forbidden	Authentication or permission issue
404	Not Found	Endpoint missing
500	Internal Server Error	Application failure
502/503/504	Gateway/service errors	Possible service outage


Attribute	Purpose
response.status_code	HTTP status code, e.g. 200
response.text	Response body as a string
response.json()	Parses a JSON response into Python objects
response.headers	HTTP response headers