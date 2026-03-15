from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()

print("Loaded key:", os.getenv("GEMINI_KEY1"))

# Load environment variables

# Load API keys from .env
API_KEYS = [
    os.getenv("GEMINI_KEY1"),
    os.getenv("GEMINI_KEY2"),
    os.getenv("GEMINI_KEY3"),
    os.getenv("GEMINI_KEY4"),
    os.getenv("GEMINI_KEY5")
]

current_key_index = 0


def get_next_key():
    global current_key_index
    key = API_KEYS[current_key_index]
    current_key_index = (current_key_index + 1) % len(API_KEYS)
    return key


def ai_explain(code, language):

    for _ in range(len(API_KEYS)):
        try:

            api_key = get_next_key()

            genai.configure(api_key=api_key) #sets the api key for gemini requests

            model = genai.GenerativeModel("gemini-2.5-flash")

            prompt = f"""
            Analyze the following {language} code.

            Give the response in this format:

            Explanation:
            - Explain each line simply

            Errors:
            - List syntax or logical errors

            Suggestions:
            - Give improvements

            Code:
            {code}
            """

            response = model.generate_content(prompt)

            text = response.text

            return {
                "explanation": [str(text)],
                "errors": [],
                "suggestions": []
            }

        except Exception as e:
            print("Key failed, switching:", e)

    return {
        "explanation": ["AI service unavailable"],
        "errors": [],
        "suggestions": []
    }