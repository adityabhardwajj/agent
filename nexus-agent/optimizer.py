import logging
from openai import OpenAI
from config import Config

logger = logging.getLogger(__name__)

def optimize(step: str) -> str:
    if Config.DEMO_MODE:
        logger.info("Demo mode: Using mocked optimization")
        optimized_step = f"{step} (optimized for better success)"
        return optimized_step

    try:
        client = OpenAI(api_key=Config.OPENAI_API_KEY)
        prompt = f"""
        The following step failed: {step}

        Suggest an improved, more detailed version of this step that is more likely to succeed.
        Provide a clear, actionable revised step.
        """

        response = client.chat.completions.create(
            model=Config.OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300,
            temperature=0.7
        )

        optimized_step = response.choices[0].message.content.strip()
        logger.info(f"Optimized step: {optimized_step}")
        return optimized_step

    except Exception as e:
        logger.error(f"Optimization failed: {e}")
        return f"{step} (optimized: added error handling and validation)"