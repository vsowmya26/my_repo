Topic	What you'll learn
logging module	Python logging fundamentals
Log levels	DEBUG, INFO, WARNING, ERROR, CRITICAL
basicConfig()	Configure logging
FileHandler	Write logs into files
Formatter	Customize log formats
Exception logging	Capture exceptions using logging.exception()
Rotating logs	Prevent unlimited log-file growth

The severity order is:

DEBUG → INFO → WARNING → ERROR → CRITICAL


Feature	logger.error()	logger.exception()
Logs error message	Yes	Yes
Captures traceback automatically	No	Yes
Must be inside exception handler	No	Generally yes
Stops script automatically	No	No

New fields:
Field	Meaning
%(name)s	Logger name
%(filename)s	Python filename
%(lineno)d	Line number
%(funcName)s	Function name
%(levelname)s	Logging level
%(asctime)s	Timestamp