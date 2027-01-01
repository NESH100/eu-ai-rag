# EU AI Act RAG Assistant (in development)

A Retrieval-Augmented Generation prototype that answers questions about the
**EU AI Act** using only the regulation text itself, with citations back to
the source pages. If the source does not support an answer, the system says
so instead of guessing.

## Design goals

1. **Traceability first.** Every answer cites the page it came from. Page
   numbers are attached at chunking time and kept through retrieval and
   generation.
2. **Grounded or silent.** A question whose best match falls below a
   similarity cutoff is refused before the language model is called. Otherwise
   the model answers only from the retrieved passages, and is told to reply
   "Not found in the source." if they don't contain the answer.
3. **Understandable over impressive.** No orchestration frameworks. Every
   step is written directly so it can be inspected and explained.

## Architecture

```
EU AI Act PDF
  -> page-aware text extraction (PyMuPDF)
  -> overlapping chunks (1,000 characters, 200 overlap) with page numbers
  -> embeddings (all-MiniLM-L6-v2, 384 dimensions)
  -> ChromaDB vector store
  -> top-5 retrieval by similarity
  -> cutoff check: below 0.45, reply "Not found in the source."
  -> Gemini answer restricted to retrieved passages, with page citations
```

Reasoning behind each choice: [docs/design-decisions.md](docs/design-decisions.md)

## Status

- [x] PDF ingestion with page numbers (144 pages)
- [x] Overlapping chunking with page metadata (825 chunks)
- [x] Embeddings and ChromaDB storage
- [x] Retrieval from the command line (`query.py`)
- [x] Cited answers and "Not found in the source." refusal (`answer.py`)
- [x] First evaluation on 10 questions (`score.py`)
- [ ] Complete answers to list questions (v2)
- [ ] More evaluation questions

## Results

Measured on 10 questions (7 answerable, 3 not) with `python score.py`, using
gemini-3.5-flash-lite.

| Version | Change | Right page in top 5 | Cutoff correct | Answered or refused correctly |
|---|---|---|---|---|
| v1 | Baseline, 1,000-character chunks | 6/7 | 8/10 | 9/10 |

The last column only checks whether a question was answered or refused, not
whether the answer is complete. Checked by hand, answers to list questions are
incomplete in v1, because chunks cut through articles:

| Question | In the Act | In the answer |
|---|---|---|
| Prohibited practices (Article 5) | 8 practices | 1 |
| Provider obligations (Article 16) | 12 items | 6 |
| Deployer obligations (Article 26) | 12 paragraphs | 4 |

## Known limitations

- **The cutoff is provisional.** On the 16 questions in `threshold_test.py`,
  the scores of the two groups overlap, so no single cutoff separates them:
  - "Do I have to tell users they are talking to a chatbot?" scores 0.34 and is
    wrongly refused, although the Act covers it.
  - "What is machine learning?" scores 0.59 and passes, so refusing it depends
    on the prompt.
- **Chunks are cut by length**, so they can start or end mid-sentence, and long
  lists are answered only in part (see Results).
- **The evaluation is small.** Ten questions show problems, but are too few for
  reliable percentages.

## Project structure

```
eu-ai-rag/
├── data/eu_ai_act.pdf        Source document
├── docs/design-decisions.md  Why the pipeline is built this way
├── ingest.py                 Load, chunk, embed and store the document
├── query.py                  Search the stored passages
├── answer.py                 Answer a question with page citations
├── threshold_test.py         Compare scores to choose the cutoff
├── eval_set.py               Evaluation questions with expected pages
├── score.py                  Run the evaluation
├── llm_hello.py              Check that the Gemini API key works
├── prototyping/              Early building-block exercises
├── requirements.txt
└── README.md
```

## Setup

```
git clone https://github.com/NESH100/eu-ai-rag.git
cd eu-ai-rag
python -m venv venv
venv\Scripts\activate          # Windows (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

To generate answers, create a file named `.env` in the project folder with your
Gemini API key. It is ignored by Git.

```
GEMINI_API_KEY=your-key
```

## Usage

Build the vector database first. It is created locally in `chroma_db/` and not
committed. Run this again after changing the chunking settings or the embedding
model.

```
python ingest.py
```

Then search the regulation, or ask a question:

```
python query.py       # shows the best matching passages, no API key needed
python answer.py      # writes an answer with page citations
```

To see how questions score against the cutoff:

```
python threshold_test.py
```

To run the evaluation (needs the API key, takes 1 to 2 minutes):

```
python score.py
```

## Source

Regulation (EU) 2024/1689 (Artificial Intelligence Act), obtained from
EUR-Lex. © European Union, reused under the EU's document reuse policy.
