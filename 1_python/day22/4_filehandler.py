import logging
from document_processing import process_document

# logger -> handler -> formatter -> app.log

logger = logging.getLogger(__name__)

file_handler = logging.FileHandler("app.log")

formatter = logging.Formatter(
                    "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S")

file_handler.setFormatter(formatter)

logging.basicConfig(level=logging.INFO,
                    handlers=[file_handler])

def main():
    logger.info("application started")
    process_document()
    logger.info("application completed")
    logger.error("application start failed!")
    logger.critical("application broke")

if __name__ == "__main__":
    main()
