# Flashcard Memory App

import pickle
import os
import random
import tkinter as tk
from tkinter import messagebox

DATA_FILE = 'flashcards.pkl'


# Load flashcards from file
def load_flashcards():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'rb') as f:
            return pickle.load(f)
    return []


# Save flashcards to file
def save_flashcards(flashcards):
    with open(DATA_FILE, 'wb') as f:
        pickle.dump(flashcards, f)


# Add a flashcard
def add_flashcard(flashcards):
    question = input("Enter the question: ")
    answer = input("Enter the answer: ")
    category = input("Enter a category (e.g., Math, History): ")
    flashcards.append({"question": question, "answer": answer, "category": category})
    save_flashcards(flashcards)
    print("Flashcard added!")


# Review flashcards (optionally by category)
def review_flashcards(flashcards):
    if not flashcards:
        print("No flashcards to review.")
        return

    categories = list(set(card['category'] for card in flashcards))
    print("Available categories:", ", ".join(categories))
    selected = input("Enter a category to review (or leave blank for all): ").strip()

    if selected:
        filtered = [card for card in flashcards if card['category'] == selected]
    else:
        filtered = flashcards[:]

    if not filtered:
        print("No flashcards in that category.")
        return

    random.shuffle(filtered)
    for card in filtered:
        input(f"\n{card['question']} (press Enter to see the answer)")
        print(f"Answer: {card['answer']}")


# Delete a flashcard
def delete_flashcard(flashcards):
    if not flashcards:
        print("No flashcards to delete.")
        return

    for i, card in enumerate(flashcards):
        print(f"{i + 1}. {card['question']} ({card['category']})")

    try:
        index = int(input("Enter the number of the flashcard to delete: ")) - 1
        if 0 <= index < len(flashcards):
            removed = flashcards.pop(index)
            save_flashcards(flashcards)
            print(f"Deleted flashcard: {removed['question']}")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Please enter a valid number.")


# Edit a flashcard
def edit_flashcard(flashcards):
    if not flashcards:
        print("No flashcards to edit.")
        return

    for i, card in enumerate(flashcards):
        print(f"{i + 1}. {card['question']} ({card['category']})")

    try:
        index = int(input("Enter the number of the flashcard to edit: ")) - 1
        if 0 <= index < len(flashcards):
            card = flashcards[index]
            print("Leave input blank to keep existing value.")
            new_question = input(f"New question [{card['question']}]: ") or card['question']
            new_answer = input(f"New answer [{card['answer']}]: ") or card['answer']
            new_category = input(f"New category [{card['category']}]: ") or card['category']

            flashcards[index] = {
                "question": new_question,
                "answer": new_answer,
                "category": new_category
            }
            save_flashcards(flashcards)
            print("Flashcard updated.")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Please enter a valid number.")


# CLI Menu
def menu():
    flashcards = load_flashcards()
    while True:
        print("\n--- Flashcard Memory App ---")
        print("1. Add flashcard")
        print("2. Review flashcards")
        print("3. Delete flashcard")
        print("4. Edit flashcard")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_flashcard(flashcards)
        elif choice == '2':
            review_flashcards(flashcards)
        elif choice == '3':
            delete_flashcard(flashcards)
        elif choice == '4':
            edit_flashcard(flashcards)
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


# GUI mode (basic version)
def show_gui():
    flashcards = load_flashcards()

    def add_card():
        q = question_entry.get().strip()
        a = answer_entry.get().strip()
        c = category_entry.get().strip()

        if q and a:
            flashcards.append({'question': q, 'answer': a, 'category': c})
            save_flashcards(flashcards)
            messagebox.showinfo("Success", "Flashcard added!")
            question_entry.delete(0, tk.END)
            answer_entry.delete(0, tk.END)
            category_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Question and Answer are required.")

    root = tk.Tk()
    root.title("Flashcard Memory App")

    tk.Label(root, text="Question:").pack()
    question_entry = tk.Entry(root, width=50)
    question_entry.pack()

    tk.Label(root, text="Answer:").pack()
    answer_entry = tk.Entry(root, width=50)
    answer_entry.pack()

    tk.Label(root, text="Category:").pack()
    category_entry = tk.Entry(root, width=50)
    category_entry.pack()

    tk.Button(root, text="Add Flashcard", command=add_card).pack(pady=10)

    root.mainloop()


# Entry Point
if __name__ == '__main__':
    print("Choose mode:")
    print("1. Command-Line Mode")
    print("2. GUI Mode")
    mode = input("Enter 1 or 2: ").strip()

    if mode == '1':
        menu()
    elif mode == '2':
        show_gui()
    else:
        print("Invalid input. Exiting.")
