# A logger is an object responsible for generating log messages.

import logging

logger = logging.getLogger("document_processor")
logging.basicConfig(level=logging.DEBUG)

logger.debug("reading document")
logger.info("document loaded")
logger.warning("unsupported format")
logger.error("extraction failed!")
