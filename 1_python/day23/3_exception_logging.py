import logging

logger = logging.getLogger(__name__)
logger.propagate = False

file_handler = logging.FileHandler("app.log")
file_handler.setLevel(logging.INFO)

logger.addHandler(file_handler)

def process_document():
    try:
        logger.info("Application started")
        result = 10/0
    except ZeroDivisionError:
        logger.error("Document processing failed", exc_info=True)
    finally:
        logger.info("Application complete!")


def main():
    process_document()


if __name__ == "__main__":
    main()
