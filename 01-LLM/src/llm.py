"""
Gemini LLM client.
"""

import json

from google import genai
from google.genai import types

from config import GEMINI_API_KEY
from schemas import LLMConfig, Person
from logger import get_logger


logger = get_logger(__name__)


class GeminiClient:
    """
    Gemini API client.
    """

    def __init__(
        self,
        config: LLMConfig | None = None,
    ):

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        self.config = config or LLMConfig()


    def ask(
        self,
        prompt: str,
    ) -> str:
        """
        Send prompt to Gemini.
        """

        try:

            response = self.client.models.generate_content(

                model=self.config.model,

                contents=prompt,

                config=types.GenerateContentConfig(

                    temperature=self.config.temperature,

                    max_output_tokens=self.config.max_tokens,

                    top_p=self.config.top_p,

                ),

            )

            # Log token usage
            if response.usage_metadata:

                logger.info(
                    f"""
Input tokens:
{response.usage_metadata.prompt_token_count}

Output tokens:
{response.usage_metadata.candidates_token_count}
"""
                )

            return response.text.strip()


        except Exception as error:

            logger.error(
                "Gemini API error: %s",
                error,
            )

            raise


    def extract_person(
        self,
        prompt: str,
    ) -> Person:
        """
        Extract structured person information
        from Gemini's response.
        """

        response = self.client.models.generate_content(

            model=self.config.model,

            contents=prompt,

        )

        data = json.loads(
            response.text
        )

        person = Person(
            **data
        )

        return person