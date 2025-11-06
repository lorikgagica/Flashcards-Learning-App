import json
import random
import tkinter as tk
from tkinter import messagebox, simpledialog

FLASHCARD_FILE = "flashcards.json"

def load_flashcards():
    try:
        with open(FLASHCARD_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_flashcards(flashcards):
    with open(FLASHCARD_FILE, "w", encoding="utf-8") as f:
        json.dump(flashcards, f, indent=4, ensure_ascii=False)

def normalize(answer):
    return ''.join(c for c in answer.lower().strip() if c.isalnum())

class FlashcardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 Flashcards (Super Friendly)")
        self.frame = tk.Frame(root, padx=24, pady=24)
        self.frame.pack()

        tk.Button(self.frame, text="➕ Add Card", command=self.add_card, width=15).grid(row=0, column=0)
        tk.Button(self.frame, text="📖 Review", command=self.review_cards, width=15).grid(row=0, column=1)
        tk.Button(self.frame, text="📊 Stats", command=self.show_stats, width=15).grid(row=0, column=2)
        tk.Button(self.frame, text="🔄 Reset Progress", command=self.reset, width=15).grid(row=0, column=3)

        self.status = tk.Label(self.frame, text="Ready!", font=("Arial", 13))
        self.status.grid(row=1, columnspan=4, pady=20)
    
    def add_card(self):
        question = simpledialog.askstring("Add Card", "Enter the question:")
        if not question: return
        answer = simpledialog.askstring("Add Card", "Enter the answer:")
        if not answer: return
        category = simpledialog.askstring("Add Card", "Category (optional):") or "General"
        cards = load_flashcards()
        cards.append({
            "question": question,
            "answer": answer,
            "category": category,
            "learned": False
        })
        save_flashcards(cards)
        messagebox.showinfo("Added!", "Flashcard added.")

    def review_cards(self):
        cards = [c for c in load_flashcards() if not c.get("learned")]
        if not cards:
            messagebox.showinfo("All done!", "🎉 No more cards to review!")
            return
        random.shuffle(cards)
        for card in cards:
            box = tk.Toplevel(self.root)
            box.title("Review")
            qlbl = tk.Label(box, text=f"❓ {card['question']}\nCategory: {card.get('category', 'General')}", font=("Arial", 14), wraplength=400)
            qlbl.pack(padx=12, pady=12)
            answer_var = tk.StringVar()
            ent = tk.Entry(box, textvariable=answer_var, font=("Arial", 14), width=28)
            ent.pack()
            result_lbl = tk.Label(box, font=("Arial", 12))
            result_lbl.pack()

            def submit():
                guess = answer_var.get()
                if guess == "?":
                    hint = card['answer'][:max(3, len(card["answer"])//3)] + "..."
                    result_lbl.config(text=f"💡 Hint: {hint}", fg="blue")
                elif normalize(guess) == normalize(card['answer']):
                    result_lbl.config(text="✅ Correct! Marked as learned.", fg="green")
                    # Mark learned immediately in file
                    allcards = load_flashcards()
                    for x in allcards:
                        if x["question"] == card["question"] and x["answer"] == card["answer"]:
                            x["learned"] = True
                    save_flashcards(allcards)
                    self.root.after(850, box.destroy)
                else:
                    result_lbl.config(text=f"❌ No, it was: {card['answer']}", fg="red")

            btn = tk.Button(box, text="Check Answer", command=submit, font=("Arial", 12))
            btn.pack(pady=6)

            box.transient(self.root)
            box.grab_set()
            self.root.wait_window(box)
            # The break is gone: goes through all cards in this session

        messagebox.showinfo("Session Finished", "👏 No more cards this round! Check stats for your progress.")

    def show_stats(self):
        cards = load_flashcards()
        num_total = len(cards)
        num_learned = sum(1 for c in cards if c.get("learned"))
        remaining = num_total - num_learned
        msg = (
            f"Total cards: {num_total}\n"
            f"Learned: {num_learned}\n"
            f"Remaining: {remaining}\n"
            f"{100 * (num_learned / num_total) if num_total else 100:.1f}% learned!"
        )
        messagebox.showinfo("Progress", msg)
        self.status.config(text=msg)

    def reset(self):
        if messagebox.askyesno("Reset All Progress", "Mark all cards as not learned?"):
            cards = load_flashcards()
            for card in cards:
                card["learned"] = False
            save_flashcards(cards)
            messagebox.showinfo("Reset", "All progress reset!")

if __name__ == "__main__":
    root = tk.Tk()
    app = FlashcardApp(root)
    root.mainloop()