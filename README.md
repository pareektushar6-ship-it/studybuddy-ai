# StudyBuddy AI 📚

A simple Python-based AI study assistant that helps students revise faster.

## What it does

1. **Summarizes study notes** — Paste any block of text (notes, textbook paragraph, article), and StudyBuddy AI extracts the most important sentences using word-frequency-based NLP scoring.
2. **Auto-generates quiz questions** — It creates fill-in-the-blank questions from your own notes, so you can test yourself before an exam.

## Why I built this

As a student, I spend a lot of time re-reading long notes before exams. I wanted a lightweight tool that could instantly pull out the key points and turn my own notes into a quick self-quiz — without needing any paid API or internet connection.

## How it works (Tech)

- Built entirely in **Python** (no external libraries needed — uses only built-in `re` and `random` modules)
- Uses a simple **extractive summarization algorithm**: it scores each sentence based on how often its important words appear in the full text, then picks the top-scoring sentences
- Uses the same word-frequency logic to pick out important keywords and blank them out for quiz questions

## How to run it

```bash
python3 studybuddy.py
```

Then paste your notes, type `END` on a new line, and press Enter. StudyBuddy AI will print:
- A 3-point summary
- 3 quiz questions with answers

## Example

**Input notes:**
> Photosynthesis is the process by which green plants convert sunlight into energy. Plants use chlorophyll to absorb sunlight. During photosynthesis, plants take in carbon dioxide and release oxygen.

**Output:**
```
--- SUMMARY ---
1. Photosynthesis is the process by which green plants convert sunlight into energy.
2. During photosynthesis, plants take in carbon dioxide and release oxygen.

--- QUIZ ---
Q1: ______ is the process by which green plants convert sunlight into energy.
Answer: Photosynthesis
```

## Build Challenges I faced

- Getting the summarization to pick genuinely *important* sentences (not just the longest ones) took a few iterations of the scoring logic.
- Making sure the quiz-blanking logic didn't accidentally blank out common/unimportant words — solved by filtering with a stopword list and a minimum word-length check.
- Keeping the tool dependency-free (no API keys, no internet needed) so it's easy for anyone to run instantly.

## Future improvements

- Add multiple-choice quiz format (not just fill-in-the-blank)
- Support summarizing PDF/DOCX files directly
- Add a simple web interface using Flask

---
Built by **Tushar Pareek**
