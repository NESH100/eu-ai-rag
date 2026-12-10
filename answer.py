from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-4-hydrogen"   # copy the exact name from your working llm_hello.py

client = genai.Client()


def ask_llm(prompt):
    interaction = client.interactions.create(model=MODEL, input=prompt)
    return interaction.output_text


if __name__ == "__main__":
    print(ask_llm("Say hello in five words."))
    