import logging
from logging.handlers import RotatingFileHandler
from day22.document_processing import process_document

logger = logging.getLogger(__name__)
file_handler = RotatingFileHandler(
        "app.log",
        maxBytes=1024,
        backupCount=3
        )

formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
        )

file_handler.setFormatter(formatter)

logging.basicConfig(level=logging.INFO,
                    handlers=[file_handler])

def main():
    logger.info("Application started")
    process_document()
    logger.info("Application complete!")

if __name__ == "__main__":
    main()
