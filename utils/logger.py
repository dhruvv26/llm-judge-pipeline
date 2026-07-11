from loguru import logger

logger.add(
    "logs/judge.log",
    rotation="5 MB",
    level="INFO"
)

def log(prompt, response):

    logger.info("=" * 80)
    logger.info("PROMPT")
    logger.info(prompt)

    logger.info("RAW RESPONSE")
    logger.info(response)