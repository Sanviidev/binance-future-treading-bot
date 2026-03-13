import logging

logger = logging.getLogger("trading_bot")
logger.setLevel(logging.INFO)

# File where logs will be stored
file_handler = logging.FileHandler("trading_bot.log")

# Log format
formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

file_handler.setFormatter(formatter)

# Prevent duplicate handlers
if not logger.handlers:
    logger.addHandler(file_handler)