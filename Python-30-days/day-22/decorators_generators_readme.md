return wrapper and return wrapper() are different:
- return wrapper returns the function itself without executing it.
- return wrapper() executes the function immediately and returns its result.

return	yield
Returns a result and ends the function	Produces a value and pauses the function
Does not resume that function	Can resume from where it paused
Commonly returns a complete result	Produces values one at a time

A generator remembers its execution position. It doesn't restart from the beginning every time you call next().
Also, once all values are consumed, calling next(servers) again raises StopIteration. A for loop handles this automatically.


1. Why is a generator more memory-efficient than a list when processing a large log file?
generator do not store the result in memory insted it yeilds the reusl, where as list store in a memory location and can be access through index value, for large file rading and finding specific str and yield only those lines generator are more memory-efficient

- Lists store all resulting elements in memory.
- Generators produce values on demand using yield.
- Generators are useful for filtering large log files incrementally.

generators still use memory for their current state and yielded value, but they avoid storing the entire result collection.

2. What happens if you call next() after a generator has exhausted all its values?
It generates StopIteration exception

3. Can you iterate over the same generator twice and get the same results? Explain why.
A generator is normally a one-time iterator. Once exhausted, it cannot restart automatically.
A generator object is consumed once. Calling its generator function again creates a new generator object.

4. For a production monitoring script that processes 1 million log entries, would you choose a list or generator? Why?
I will choose generator, for large file rading and finding specific str and yield only those lines generator are more memory-efficient


1. Difference between return and yield
Partially correct – 7/10
You have the basic idea, but let's refine it.
- return sends a result back and terminates the function.
- yield produces a value and pauses the generator, allowing it to resume from that point when another value is requested.

return terminates; yield pauses and resumes.

finally executes whether the function succeeds or raises an exception.