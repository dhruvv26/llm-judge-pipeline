import os
import time

import google.generativeai as genai

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

MODEL_NAME = os.getenv("JUDGE_MODEL")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(MODEL_NAME)


def judge(prompt):
    """
    Calls Gemini Judge.

    Includes retry logic.
    """

    retries = 3

    for attempt in range(retries):

        try:

            response = model.generate_content(
                prompt,
                generation_config={
                    "temperature": 0,
                    "max_output_tokens": 2048
                }
            )

            return response.text

        except Exception as e:

            print(f"\nRetry {attempt+1}/{retries}")

            print(e)

            if attempt == retries - 1:
                raise

            time.sleep(5)