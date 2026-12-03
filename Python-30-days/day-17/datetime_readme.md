Class	Purpose	Example
date	Work with dates	2026-12-02
time	Work with time	14:30:00
datetime	Work with date and time together	2026-12-02 14:30
timedelta	Calculate time differences	2 hours, 3 days

Directive	Meaning	Example
%Y	Four-digit year	2026
%m	Month	12
%d	Day	02
%H	Hour (24-hour)	16
%M	Minutes	44
%S	Seconds	30

strftime() → datetime object to formatted string.
strptime() → string to datetime object.


Concept	Purpose
datetime.now()	Get current date and time
strftime()	Convert datetime to formatted string
strptime()	Convert string to datetime
timedelta	Calculate time differences
.total_seconds()	Get total duration in seconds
//	Integer division
%	Remainder

st_atime → Last access time.
st_mtime → Last modification time.
st_ctime → Metadata change time on Unix; creation time on Windows.

1. What is the difference between:
datetime.now() Can accept a timezone argument
datetime.today()  does not accept a timezone argument.

Both gives same output 
Do both return the current date and time? Yes
Do either provide timezone information by default? No 

2. What is the difference between:
datetime.strftime()  - Convert datetime to formatted string
datetime.strptime() - Convert string to datetime
f in strftime → format.
p in strptime → parse.

3. What is timedelta in Python?
timedelta represents a duration or difference between two dates or times.
How would you use it to:
- Calculate server downtime? - Server went down at 10:00 AM.
- Server recovered at 11:30 AM.
How do we calculate downtime?

Hint: You need two datetime objects.
from datetime import datetimedown_time = datetime(2026, 12, 3, 10, 0)recovery_time = datetime(2026, 12, 3, 11, 30)downtime = recovery_time - down_timeprint(downtime)



Output:
1:30:00


This means the server experienced 1 hour and 30 minutes of downtime.

In production monitoring, you can convert this duration into seconds using:
- Find a timestamp from 24 hours ago? datetime.now() - timedelta(hours=24)
- Identify log files older than 7 days? - datetime.now() - timedelta(days=7)


4. What is the difference between:
file.stat().st_atime - last accessed time
file.stat().st_mtime - last modified time
file.stat().st_ctime - creation time

Which one would you use to identify stale log files and why? I will use st_mtime ,because to caluclate the stale time we need to know how longthe file was not being changed 

5. You have an SSL certificate that expires on 2026-12-10.

Your monitoring script runs every day.

How would you classify its status using these thresholds?
Days remaining	Status
30 or more	HEALTHY
7–29	WARNING
0–6	CRITICAL
Below 0	EXPIRED

Explain how you would calculate the remaining days and why you should check EXPIRED before the other conditions.
I will calculate the remaining days for expiry as expiry_time - current time 

if expiry time < current time  then I would classify it as already expired

if days_remaining < 7  - critical
elif days_remaining < 30 - Warning
else its helathy 

expiry_date = "2026-12-10"
expiry = expiry_date.date()
days_remaining = expiry - datetime.now().date()
if expiry < datetime.now().date() :
    print("expireed")
else :
    if days_remaining > 7:
    print("CRITICAL")  
    elif days_remaining < 30:
    print("Warning")
    else :
    print("helathy")