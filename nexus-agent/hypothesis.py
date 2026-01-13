import logging
from openai import OpenAI
from config import Config

logger = logging.getLogger(__name__)

class HypothesisGenerator:
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY) if not Config.DEMO_MODE else None

    def generate_hypotheses(self, domain: str, num_hypotheses: int = 3) -> list[str]:
        """
        Generate novel hypotheses in the given domain.
        """
        if Config.DEMO_MODE:
            logger.info("Demo mode: Using mocked hypotheses")
            return [
                f"A novel AI algorithm for {domain} that uses quantum-inspired optimization.",
                f"A self-adaptive system in {domain} with real-time feedback loops.",
                f"An evolutionary model for {domain} that generates new concepts autonomously."
            ]

        try:
            prompt = f"""
            Generate {num_hypotheses} original, innovative hypotheses or ideas in the domain of {domain}.
            Each hypothesis should be a concise statement describing a new technology, algorithm, or concept that hasn't been widely explored.
            Focus on cutting-edge, futuristic ideas that could lead to breakthroughs.
            Make them specific and actionable for further development.

            Format: List them as bullet points.
            """

            response = self.client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=800,
                temperature=0.9  # Higher creativity
            )

            hypotheses_text = response.choices[0].message.content.strip()
            logger.info(f"Generated hypotheses: {hypotheses_text}")

            hypotheses = []
            for line in hypotheses_text.split('\n'):
                line = line.strip()
                if line.startswith('- ') or line.startswith('* '):
                    hypotheses.append(line[2:].strip())

            return hypotheses[:num_hypotheses]

        except Exception as e:
            logger.error(f"Error generating hypotheses: {e}")
            return []

    def evolve_hypothesis(self, hypothesis: str, feedback: str) -> str:
        """
        Refine a hypothesis based on feedback.
        """
        if Config.DEMO_MODE:
            return f"Evolved: {hypothesis} - Improved with {feedback}"

        try:
            prompt = f"""
            Refine the following hypothesis based on the feedback provided.
            Original hypothesis: {hypothesis}
            Feedback: {feedback}

            Provide an improved version of the hypothesis that addresses the feedback.
            Make it more innovative and feasible.
            """

            response = self.client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=400,
                temperature=0.8
            )

            evolved = response.choices[0].message.content.strip()
            logger.info(f"Evolved hypothesis: {evolved}")
            return evolved

        except Exception as e:
            logger.error(f"Error evolving hypothesis: {e}")
            return hypothesis