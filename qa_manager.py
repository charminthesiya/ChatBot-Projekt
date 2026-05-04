import csv
import os

CSV_PATH = "questions.csv"


class QAManager:

    def __init__(self, debug=False):
        self.debug = debug
        self.ensure_csv_exists()

    def log(self, msg):
        if self.debug:
            print(f"[DEBUG] {msg}")

    # ------------------------------
    # Ensure CSV exists
    # ------------------------------
    def ensure_csv_exists(self):
        if not os.path.exists(CSV_PATH):
            with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["id", "question", "answer"])

    # ------------------------------
    # Load questions
    # ------------------------------
    def load_questions(self):
        try:
            with open(CSV_PATH, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                return list(reader)
        except Exception as e:
            self.log(f"ERROR loading CSV: {e}")
            return []

    # ------------------------------
    # Save questions
    # ------------------------------
    def save_questions(self, questions):
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "question", "answer"])
            for i, q in enumerate(questions, start=1):
                writer.writerow([i, q["question"], q["answer"]])

    # ------------------------------
    # List questions
    # ------------------------------
    def list_questions(self):
        questions = self.load_questions()
        if not questions:
            print("No questions found.")
            return

        for q in questions:
            print(f"{q['id']}. {q['question']} → {q['answer']}")

    # ------------------------------
    # Add question
    # ------------------------------
    def add_question(self, question, answer):
        questions = self.load_questions()
        questions.append({"question": question, "answer": answer})
        self.save_questions(questions)
        print("Question added.")

    # ------------------------------
    # Remove question
    # ------------------------------
    def remove_question(self, question_text):
        questions = self.load_questions()
        filtered = [
            q for q in questions
            if q["question"].lower() != question_text.lower()
        ]

        if len(filtered) == len(questions):
            print("No question found.")
            return

        self.save_questions(filtered)
        print("Question removed.")

    # ------------------------------
    # Edit question + answer
    # ------------------------------
    def edit_question(self, old_question, new_question, new_answer):
        questions = self.load_questions()
        updated = False

        for q in questions:
            if q["question"].lower() == old_question.lower():
                q["question"] = new_question
                q["answer"] = new_answer
                updated = True

        if updated:
            self.save_questions(questions)
            print("Question updated.")
        else:
            print("Question not found.")

    # ------------------------------
    # CSV IMPORT HANDLING (Task 19)
    # ------------------------------
    def import_csv(self, filepath):

        # invalid path
        if not os.path.exists(filepath):
            print("⚠ ERROR: File does not exist.")
            return

        # bad extension
        if not filepath.endswith(".csv"):
            print("⚠ ERROR: Only CSV files allowed.")
            return

        try:
            with open(filepath, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)

                # corrupted CSV or missing columns
                if "question" not in reader.fieldnames or "answer" not in reader.fieldnames:
                    print("⚠ ERROR: CSV format invalid.")
                    return

                imported = list(reader)

        except PermissionError:
            print("⚠ ERROR: No permission to read file.")
            return

        except csv.Error:
            print("⚠ ERROR: CSV is corrupted.")
            return

        except Exception as e:
            print(f"⚠ ERROR: Unexpected error: {e}")
            return

        # save imported questions
        final_data = []
        for row in imported:
            final_data.append({
                "question": row["question"],
                "answer": row["answer"]
            })

        self.save_questions(final_data)
        print("CSV imported successfully.")

