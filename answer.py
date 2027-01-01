import time

from dotenv import load_dotenv
from google import genai

from query import search, CUTOFF

load_dotenv()

MODEL = "gemini-3.5-flash-lite"
NOT_FOUND = "Not found in the source."

client = genai.Client()


def ask_llm(prompt):
    """Ask Gemini. Wait at most 60 seconds and try up to 3 times."""
    for attempt in range(3):
        try:
            interaction = client.interactions.create(model=MODEL, input=prompt, timeout=60)
            return interaction.output_text
        except Exception as error:
            print("[no answer, trying again]", error)
            time.sleep(10)
    raise SystemExit("Gemini is not answering. Try again later.")


def build_prompt(question, hits):
    passages = ""
    for i, h in enumerate(hits, 1):
        passages += f"[{i}] (page {h['page']})\n{h['text']}\n\n"

    return f"""Answer the question using ONLY the passages below. Do not use any other knowledge.
After every claim, cite the page it comes from, in this format: [p. 62].
If the passages do not contain the answer, reply with exactly this sentence and nothing else: {NOT_FOUND}

Passages:
{passages}
Question: {question}"""


def answer(question):
    hits = search(question)
    print(f"[debug] best similarity {hits[0]['similarity']:.2f}, page {hits[0]['page']}, cutoff {CUTOFF}")
    if hits[0]["similarity"] < CUTOFF:
        return NOT_FOUND
    return ask_llm(build_prompt(question, hits))


if __name__ == "__main__":
    while True:
        question = input("\nQuestion (press Enter to quit): ").strip()
        if not question:
            break
        print("\n" + answer(question))