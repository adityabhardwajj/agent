import logging
import os
from openai import OpenAI
from config import Config

logger = logging.getLogger(__name__)

def execute(step: str) -> str:
    if Config.DEMO_MODE:
        logger.info("Demo mode: Using mocked execution")
        result = f"Successfully executed: {step}"
        return result

    try:
        client = OpenAI(api_key=Config.OPENAI_API_KEY)
        prompt = f"""
        Execute the following step by generating appropriate code or actions.
        Step: {step}

        If this involves creating code, provide the complete code snippet.
        If it's an action, describe what was done.
        Respond with a summary of the execution result.
        """

        response = client.chat.completions.create(
            model=Config.OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1000,
            temperature=0.5
        )

        result = response.choices[0].message.content.strip()
        logger.info(f"Worker execution result: {result}")
        if "```" in result:
            _save_generated_code(step, result)

        return f"Successfully executed: {step}. Result: {result}"

    except Exception as e:
        logger.error(f"Execution failed: {e}")
        return f"Failed to execute: {step}. Error: {str(e)}"

def _save_generated_code(step: str, result: str):
    try:
        code_blocks = []
        lines = result.split('\n')
        in_code = False
        code = []
        for line in lines:
            if line.strip().startswith('```'):
                if in_code:
                    code_blocks.append('\n'.join(code))
                    code = []
                in_code = not in_code
            elif in_code:
                code.append(line)

        if code_blocks:
            filename = f"generated_{step.replace(' ', '_').lower()[:20]}.py"
            with open(filename, 'w') as f:
                f.write(code_blocks[0])
            logger.info(f"Saved generated code to {filename}")
    except Exception as e:
        logger.warning(f"Failed to save generated code: {e}")