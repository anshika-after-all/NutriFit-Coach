# backend/observability/logging_utils.py

import logging

logger = logging.getLogger("health_agent_app")
logger.setLevel(logging.INFO)

if not logger.handlers:
    ch = logging.StreamHandler()
    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(name)s - %(message)s"
    )
    ch.setFormatter(formatter)
    logger.addHandler(ch)


def log_agent_event(agent_name: str, message: str):
    logger.info(f"[{agent_name}] {message}")
