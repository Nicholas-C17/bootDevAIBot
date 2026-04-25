import os

from dotenv import load_dotenv

load_dotenv()

from google import genai

api_key = os.environ.get("GEMINI_API_KEY")

client= genai.Client(api_key=api_key)











response=client.models.generate_content(
    model="gemini-2.5-flash",contents= "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")

if (response.usage_metadata ==None):
    raise RuntimeError ("hhelpful message")

promptTokens=response.usage_metadata.prompt_token_count
responseTokens= response.usage_metadata.total_token_count

print(f"User prompt: {response.contents}")
print(f"Prompt tokens: {promptTokens}")
print(f"Response tokens: {responseTokens}")
print(f"Response:\n {response.text}")



