import logging
from openai import OpenAI
from config import Config

logger = logging.getLogger(__name__)

def plan(goal: str) -> list[str]:
    if Config.DEMO_MODE:
        logger.info("Demo mode: Using mocked planning")
        steps = [
            f"Analyze the goal '{goal}'",
            f"Analyze the goal '{goal}'",
            f"Gather resources for '{goal}'",
            f"Execute the main task for '{goal}'",
        ]
        return steps

    try:
        client = OpenAI(api_key=Config.OPENAI_API_KEY)
        prompt = f"""
        Break down the following goal into 4-6 clear, sequential, actionable steps.
        Goal: {goal}

        Provide the steps as a numbered list, each step starting with "Step X:".
        Make sure steps are logical and build upon each other.
        """

        response = client.chat.completions.create(
            model=Config.OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.7
        )

        steps_text = response.choices[0].message.content.strip()
        logger.info(f"Planner AI response: {steps_text}")
        steps = []
        for line in steps_text.split('\n'):
            line = line.strip()
            if line.startswith('Step ') and ':' in line:
                step = line.split(':', 1)[1].strip()
                steps.append(step)

        if not steps:
            raise ValueError("No valid steps parsed from AI response")

        logger.info(f"Planned steps: {steps}")
        return steps

    except Exception as e:
        logger.error(f"Planning failed: {e}")
        raise Exception(f"Failed to plan goal: {e}")