from google import genai
from dotenv import load_dotenv
load_dotenv()

MODEL = "gemini-4-hydrogen"   # copy the current name from Google's quickstart

client = genai.Client()
interaction = client.interactions.create(model=MODEL, input="Say hello in five words.")
print(interaction.output_text)










