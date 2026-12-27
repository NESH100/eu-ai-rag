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
- [ ] Evaluation: 10 questions are written (`eval_set.py`), but most expected
      pages and the scoring script are still missing

## Known limitations

- **The cutoff is provisional.** On the 16 questions in `threshold_test.py`,
  the scores of the two groups overlap, so no single cutoff separates them:
  - "Do I have to tell users they are talking to a chatbot?" scores 0.34 and is
    wrongly refused, although the Act covers it.
  - "What is machine learning?" scores 0.59 and passes, so refusing it depends
    on the prompt.
- **Chunks are cut by length**, so they can start or end mid-sentence.
- **Answer quality has not been measured yet.**

## Project structure

```
eu-ai-rag/
├── data/eu_ai_act.pdf        Source document
├── docs/design-decisions.md  Why the pipeline is built this way
├── ingest.py                 Load, chunk, embed and store the document
├── query.py                  Search the stored passages
├── answer.py                 Answer a question with page citations
├── threshold_test.py         Compare scores to choose the cutoff
├── eval_set.py               Evaluation questions (in progress)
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

## Source

Regulation (EU) 2024/1689 (Artificial Intelligence Act), obtained from
EUR-Lex. © European Union, reused under the EU's document reuse policy.
