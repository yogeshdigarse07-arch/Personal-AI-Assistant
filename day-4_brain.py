import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key = os.getenv("GEMINI_API_KEY"))

def askAI(question):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"answer concisely in 2 simple sentences: {question}"

        )
        return response.text
    except Exception as e:
        return"Abhi AI server se sampark nahi ho pa raha hai."

if __name__ == "__main__":
    print(askAI("python kya hai"))