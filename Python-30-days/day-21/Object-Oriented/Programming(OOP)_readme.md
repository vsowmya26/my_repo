Understanding classes and objects
Imagine you have 100 production servers.

Each server has:
- Server name
- CPU utilization
- Memory utilization
- Disk utilization
You want to monitor all 100 servers.

Without OOP, you might maintain dictionaries and functions separately.

With OOP, you can create a common blueprint called a class and create individual server objects from it.
1. What is a class?
A class is a blueprint or template used to create objects.
2. What is an object?
An object is an instance of a class.

1. Difference between class and object
Correct – 10/10
Your explanation is accurate:
- Class: A blueprint that defines how objects should be created.
- Object: An instance created using that class.
2. Why do we use self?
Correct – 10/10
Exactly! self refers to the current object.

For example:
server1 = Server("web-01", 45, 60, 50)server2 = Server("db-01", 95, 95, 96)


When server1 is initialized, self refers to server1.

When server2 is initialized, self refers to server2.

This allows each object to maintain its own attributes.


A single underscore indicates that _cpu is intended for internal use.
Double underscore introduces name mangling:

Naming	Example	Meaning
Public	self.cpu	Intended for normal external access
Protected convention	self._cpu	Intended for internal/subclass use
Private convention	self.__cpu	Name mangling to avoid accidental access