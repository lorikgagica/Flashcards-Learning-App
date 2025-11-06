# 🧠 Flashcards Learning App (with Tkinter GUI)

This project provides an **interactive flashcard learning app** built in Python using Tkinter, with persistent storage in a JSON file and full support for categories. Practice, track, and grow your knowledge with instant feedback and progress stats!

---

## ✨ Features

- **GUI (Desktop interface) with Tkinter:** No terminal commands, all in windows and dialogs.
- **Add flashcards** with custom `question`, `answer`, and `category` for each card.
- **Review mode**: Shows each card, lets you input answers, gives feedback (✅/❌), and marks learned status immediately.
- **Hint system**: Just enter `?` for a clue!
- **Progress tracking**: View number learned, remaining, and percentage mastered.
- **Persistent storage**: All cards and progress in `flashcards.json`.
- **Reset progress**: Start again anytime.
- **All without extra dependencies**: Only Python (Tkinter is built-in).

---

## 🚀 How to Run

1. **Python 3 required (Tkinter is standard)**
2. **Place both `flashcards.py` and `flashcards.json` in the same folder.**
3. **Run:**  
    ```
    python flashcards.py
    ```
    or double-click the script.

---

## 🧑‍💻 Usage

- **➕ Add Card:** Enter a question, answer, and category. Card will be saved.
- **📖 Review:** Practice random cards you haven't learned (answer correctly to mark as learned, hint always available).
- **📊 Stats:** See overall progress and breakdown.
- **🔄 Reset:** Want to review again? Remove all 'learned' marks in one click.
- **Category shown on every review card to organize subjects!**

---

## 🗂️ Data Format (flashcards.json)

Each card:
{
"question": "...",
"answer": "...",
"category": "...",
"learned": false
}

- **Add/edit more directly or with the app.**
- **Cards with `"learned": true` are not shown in review mode.**

---

## 📄 License

MIT License — free for learning, teaching, and tinkering.

---

A great fit for students and anyone wanting a personal study tool!  
Edit or expand as needed for advanced features (import/export, decks, spaced repetition).
