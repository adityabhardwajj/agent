import logging
import sys
from planner import plan
from worker import execute
from critic import review
from optimizer import optimize
from hypothesis import HypothesisGenerator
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

class Orchestrator:
    def __init__(self):
        try:
            Config.validate()
            logger.info("Configuration validated successfully")
        except ValueError as e:
            logger.error(f"Configuration error: {e}")
            raise

    def run(self, goal: str):
        logger.info(f"Starting orchestration for goal: {goal}")

        try:
            # Generate novel hypotheses
            hyp_gen = HypothesisGenerator()
            hypotheses = hyp_gen.generate_hypotheses(goal, 3)
            logger.info(f"Generated hypotheses: {hypotheses}")

            # Select the first hypothesis or use goal if none
            selected_hyp = hypotheses[0] if hypotheses else goal
            logger.info(f"Selected hypothesis: {selected_hyp}")

            steps = plan(selected_hyp)
            logger.info(f"Planned steps: {steps}")

            for i, step in enumerate(steps, 1):
                logger.info(f"Executing Step {i}: {step}")

                success = self._execute_with_retry(step, i)
                if success:
                    logger.info(f"Step {i} completed successfully.")
                else:
                    logger.warning(f"Step {i} failed after all retries.")

        except Exception as e:
            logger.error(f"Orchestration failed: {e}")
            raise
        finally:
            logger.info(f"Orchestration completed for goal: {goal}")

    def _execute_with_retry(self, step: str, step_number: int) -> bool:
        for attempt in range(1, Config.MAX_RETRIES + 1):
            try:
                logger.info(f"Attempt {attempt} for Step {step_number}")
                result = execute(step)
                logger.info(f"Execution result: {result}")
                success = review(result)
                logger.info(f"Review result: {'Success' if success else 'Failure'}")

                if success:
                    return True

                if attempt < Config.MAX_RETRIES:
                    logger.info("Step failed. Optimizing and retrying...")
                    step = optimize(step)
                    logger.info(f"Optimized step: {step}")

            except Exception as e:
                logger.error(f"Error in attempt {attempt}: {e}")
                if attempt == Config.MAX_RETRIES:
                    return False

        return False