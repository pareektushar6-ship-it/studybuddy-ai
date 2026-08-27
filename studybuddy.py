"""
StudyBuddy AI - A simple command-line study assistant
Built by Tushar Pareek

What it does:
1. Takes a block of study notes (text) as input
2. Summarizes the notes into key points (extractive summarization - no external API needed)
3. Auto-generates simple quiz questions from the notes to help with revision

This works fully offline using basic NLP techniques (word frequency scoring),
so it needs no paid API key and runs instantly.
"""

import re
import random


def clean_text(text):
    """Split text into clean sentences."""
    text = text.replace("\n", " ")
    sentences = re.split(r'(?<=[.!?]) +', text.strip())
    sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
    return sentences


def get_word_frequencies(sentences):
    """Calculate how important each word is based on frequency."""
    stopwords = set([
        "the", "is", "a", "an", "and", "or", "of", "to", "in", "on",
        "for", "with", "as", "by", "at", "it", "this", "that", "are",
        "was", "were", "be", "been", "has", "have", "had", "from",
        "which", "these", "those", "such", "can", "will", "would"
    ])
    freq = {}
    for sentence in sentences:
        words = re.findall(r'\w+', sentence.lower())
        for word in words:
            if word not in stopwords:
                freq[word] = freq.get(word, 0) + 1
    return freq


def summarize(text, num_sentences=3):
    """Pick the most 'important' sentences based on word frequency scoring."""
    sentences = clean_text(text)
    if len(sentences) <= num_sentences:
        return sentences

    freq = get_word_frequencies(sentences)
    scores = []
    for sentence in sentences:
        words = re.findall(r'\w+', sentence.lower())
        score = sum(freq.get(word, 0) for word in words)
        scores.append((score, sentence))

    scores.sort(key=lambda x: x[0], reverse=True)
    top_sentences = [s for _, s in scores[:num_sentences]]

    # Keep original order for readability
    ordered_summary = [s for s in sentences if s in top_sentences]
    return ordered_summary


def generate_quiz(text, num_questions=3):
    """Generate simple fill-in-the-blank quiz questions from key sentences."""
    sentences = clean_text(text)
    freq = get_word_frequencies(sentences)

    # Find sentences with strong keywords
    candidates = []
    for sentence in sentences:
        words = re.findall(r'\w+', sentence)
        for word in words:
            if freq.get(word.lower(), 0) >= 2 and len(word) > 4:
                candidates.append((sentence, word))

    random.shuffle(candidates)
    questions = []
    used_sentences = set()

    for sentence, keyword in candidates:
        if sentence in used_sentences:
            continue
        blanked = re.sub(r'\b' + re.escape(keyword) + r'\b', "______", sentence, count=1)
        questions.append({"question": blanked, "answer": keyword})
        used_sentences.add(sentence)
        if len(questions) >= num_questions:
            break

    return questions


def main():
    print("=" * 50)
    print("   StudyBuddy AI - Your Personal Study Assistant")
    print("=" * 50)
    print("\nPaste your study notes below.")
    print("When done, type 'END' on a new line and press Enter.\n")

    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    notes = " ".join(lines)

    if len(notes.strip()) < 20:
        print("\nPlease enter longer notes for better results.")
        return

    print("\n--- SUMMARY (Key Points) ---")
    summary = summarize(notes, num_sentences=3)
    for i, point in enumerate(summary, 1):
        print(f"{i}. {point}")

    print("\n--- QUIZ TIME (Fill in the blanks) ---")
    quiz = generate_quiz(notes, num_questions=3)
    if not quiz:
        print("Not enough content to generate quiz questions. Try longer notes.")
    else:
        for i, q in enumerate(quiz, 1):
            print(f"\nQ{i}: {q['question']}")
        print("\n--- ANSWERS ---")
        for i, q in enumerate(quiz, 1):
            print(f"Q{i}: {q['answer']}")

    print("\nHappy studying! 📚")


if __name__ == "__main__":
    main()
