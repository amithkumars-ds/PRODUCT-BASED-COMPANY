# Using __name__ to use the filename as logger name when we have multiple loggers

import logging

logger = logging.getLogger(__name__)

def process_document():
    logger.info("model training started")
    logger.warning("unsupported format")

    return None
