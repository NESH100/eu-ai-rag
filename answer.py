from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-4-hydrogen"   # copy the exact name from your working llm_hello.py

client = genai.Client()


def ask_llm(prompt):
    interaction = client.interactions.create(model=MODEL, input=prompt)
    return interaction.output_text


def build_prompt(question, hits):
    passages = ""
    for i, h in enumerate(hits, 1):
        passages += f"[{i}] (page {h['page']})\n{h['text']}\n\n"

    return f"""____
____
____

Passages:
{passages}
Question: {question}"""

if __name__ == "__main__":
    fake_hits = [{"page": 62, "text": "Providers of high-risk AI systems shall ensure compliance."}]
    print(build_prompt("What must providers do?", fake_hits))
