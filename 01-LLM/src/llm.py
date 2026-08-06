#"""
#Gemini client wrapper.
#"""
#
#from google import genai
#
#from config import GEMINI_API_KEY
#from logger import get_logger
#
#logger = get_logger(__name__)
#
#
#class GeminiClient:
#    """
#    Gemini API wrapper.
#    """
#
#    def __init__(self):
#        self.client = genai.Client(api_key=GEMINI_API_KEY)
#
#    def ask(self, prompt: str) -> str:
#        """
#        Send prompt to Gemini.
#        """
#
#        try:
#
#            response = self.client.models.generate_content(
#                model="gemini-flash-latest",
#                contents=prompt,
#            )
#
#            return response.text
#
#        except Exception as error:
#
#            logger.error(error)
#
#            raise

"""
Gemini client wrapper.
"""

from google import genai

from config import GEMINI_API_KEY
from logger import get_logger


logger = get_logger(__name__)


class GeminiClient:
    """
    Gemini API wrapper.
    """

    def __init__(self):
        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

    def ask(
        self,
        prompt: str,
    ) -> str:
        """
        Send prompt to Gemini.
        """

        try:

            response = self.client.models.generate_content(
                model="gemini-flash-latest",
                contents=prompt,
            )

            return response.text.strip()

        except Exception as error:

            logger.error(
                "Gemini API error: %s",
                error
            )

            raise