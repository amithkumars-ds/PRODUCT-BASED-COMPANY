# Logging is the systematic recording of events that happen inside an application.

# Log levels,
# 1. DEBUG 10: Detailed technical information useful during development
# 2. INFO 20: Normal application events
# 3. WARNING 30: Something unexpected happened, but the application can continue
# 4. ERROR 40: An operation failed
# 5. CRITICAL 50: A severe failure that may prevent the application from continuing

import logging

logging.basicConfig(level=logging.INFO) # processes log records only over value of logging.LEVEL

logging.debug("Debugging Information")
logging.info("Application started")
logging.warning("Low disk space")
logging.error("Document processing failed")
logging.critical("Database unavailable")


