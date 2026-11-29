# Placeholder,	What it displays
# %(asctime)s,	Timestamp
# %(levelname)s,Log level (INFO, ERROR, etc.)
# %(name)s,   	Logger name
# %(message)s,	Actual log message

import logging
from document_processing import process_document

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S")

def main():
    logger.info("testing logger started")
    process_document()
    logger.info("logger testing completed")


if __name__ == "__main__":
    main()
