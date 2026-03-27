import os
from google import genai
from dotenv import load_dotenv

# 1. Load your .env file
load_dotenv()

# 2. Initialize the Client (The API key is passed here)
# It automatically looks for "GEMINI_API_KEY" in your .env
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ask_ai(prompt):
    try:
        # 3. Use the client.models service to generate content
        # Note the change from 'GenerativeModel' to 'client.models.generate_content'
        response = client.models.generate_content(
            model="gemini-2.0-flash", 
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"