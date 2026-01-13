import logging
from openai import OpenAI
from config import Config

logger = logging.getLogger(__name__)

def review(result: str) -> bool:
    if Config.DEMO_MODE:
        logger.info("Demo mode: Using mocked review")
        return "Successfully" in result

    try:
        client = OpenAI(api_key=Config.OPENAI_API_KEY)
        prompt = f"""
        Review the following execution result and determine if the step was successful.
        Result: {result}

        Respond with only "SUCCESS" or "FAILURE" followed by a brief explanation.
        """

        response = client.chat.completions.create(
            model=Config.OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200,
            temperature=0.3
        )

        review_text = response.choices[0].message.content.strip().upper()
        logger.info(f"Critic review: {review_text}")

        success = "SUCCESS" in review_text
        logger.info(f"Review result: {'Success' if success else 'Failure'}")
        return success

    except Exception as e:
        logger.error(f"Review failed: {e}")
        return False