import logging
from logging.handlers import TimedRotatingFileHandler
from document_processing import process_document

logger = logging.getLogger(__name__)

file_handler = TimedRotatingFileHandler(
        "app.log",
        when="midnight",
        interval=1,
        backupCount=7)

formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
        )

file_handler.setFormatter(formatter)

logging.basicConfig(level=logging.DEBUG,
                    handlers=[file_handler])



def main():
    for _ in range(1000):
        logging.info("Starting Application")
        process_document()
        logging.warning("Internet unstable")
        logging.error("Error faced")
        logging.critical("Platform down")
        logging.debug("Application restarting....")
        logging.info("Application working")
        logging.info("Application complete!")


if __name__ == "__main__":
    main()
