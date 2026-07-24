from openai import OpenAI
from config import OPENAI_API_KEY


class ChatAgent:
    """
    A simple AI Chat Agent using OpenAI.
    """

    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def chat(self, user_message: str) -> str:
        """
        Sends the user message to OpenAI and returns the response.
        """

        try:
            response = self.client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful AI assistant. "
                            "Answer politely and clearly."
                        ),
                    },
                    {
                        "role": "user",
                        "content": user_message,
                    },
                ],
            )

            return response.choices[0].message.content

        except Exception as ex:
            return f"Error: {str(ex)}"