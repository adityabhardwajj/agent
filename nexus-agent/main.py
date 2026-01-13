import logging
import sys
from orchestrator import Orchestrator
from config import Config

logging.basicConfig(
    level=getattr(logging, Config.LOG_LEVEL.upper()),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(Config.LOG_FILE),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

def main():
    try:
        logger.info("Starting Nexus Agent")
        Config.validate()
        orchestrator = Orchestrator()
        goal = "Build a simple web application"
        orchestrator.run(goal)
        logger.info("Nexus Agent completed successfully")
    except Exception as e:
        logger.error(f"Application failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()