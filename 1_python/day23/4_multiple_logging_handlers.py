import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger()
logger.setLevel(logging.DEBUG)

# 1. Console Handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# 2. General application log
app_handler = RotatingFileHandler(
        "app.log",
        maxBytes=5*1024*1024,
        backupCount=3
        )
app_handler.setLevel(logging.INFO)

# 3. Error only log
error_handler = RotatingFileHandler(
        "errors.log",
        maxBytes=2*1024*1024,
        backupCount=3
        )
error_handler.setLevel(logging.ERROR)

# Common Formatter
formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S")

for handler in [console_handler, app_handler, error_handler]:
    handler.setFormatter(formatter)
    logger.addHandler(handler)




def main():
    module_logger = logging.getLogger(__name__)
    module_logger.info("Application started")
    module_logger.warning("Internet unstable")
    module_logger.error("Document processing failed")
    module_logger.critical("Database unavailable")



if __name__ == "__main__":
    main()
