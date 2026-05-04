# import csv
# import random


# def load_trivia_from_csv(filepath="trivia_questions.csv"):
#     """
#     Load trivia questions from a CSV file.

#     Expected columns:
#     question, option_a, option_b, option_c, option_d, correct_index

#     correct_index must be 0,1,2,3 (for A,B,C,D).
#     """
#     questions = []

#     try:
#         with open(filepath, newline="", encoding="utf-8") as f:
#             reader = csv.DictReader(f)

#             required = [
#                 "question",
#                 "option_a",
#                 "option_b",
#                 "option_c",
#                 "option_d",
#                 "correct_index"
#             ]

#             # Validate header
#             if not all(col in reader.fieldnames for col in required):
#                 print("⚠ ERROR: Trivia CSV missing required columns.")
#                 return []

#             for row_num, row in enumerate(reader, start=2):  # row 1 is header
#                 # Skip fully empty lines
#                 if not row or all((value is None or str(value).strip() == "") for value in row.values()):
#                     continue

#                 try:
#                     question_text = row["question"].strip()
#                     if not question_text:
#                         continue  # skip empty question

#                     options = [
#                         row["option_a"].strip(),
#                         row["option_b"].strip(),
#                         row["option_c"].strip(),
#                         row["option_d"].strip()
#                     ]

#                     # Skip rows with missing options
#                     if any(opt == "" for opt in options):
#                         print(f"⚠ Skipping row {row_num}: missing option.")
#                         continue

#                     ci_raw = row["correct_index"].strip()
#                     if not ci_raw.isdigit():
#                         print(f"⚠ Skipping row {row_num}: invalid correct_index '{ci_raw}'.")
#                         continue

#                     ci = int(ci_raw)
#                     if ci < 0 or ci >= len(options):
#                         print(f"⚠ Skipping row {row_num}: correct_index out of range.")
#                         continue

#                     questions.append({
#                         "question": question_text,
#                         "options": options,
#                         "correct_index": ci
#                     })

#                 except Exception as e:
#                     print(f"⚠ Skipping a malformed trivia row at line {row_num}: {e}")
#                     continue

#     except FileNotFoundError:
#         print("⚠ Trivia CSV not found. No trivia questions loaded.")
#     except PermissionError:
#         print("⚠ Permission denied reading trivia CSV.")
#     except Exception as e:
#         print(f"⚠ Unexpected CSV error: {e}")

#     return questions


# # ✅ Load questions BEFORE the class uses them
# TRIVIA_QUESTIONS = load_trivia_from_csv()


# class TriviaSession:
#     def __init__(self, total_questions=10, difficulty="Standard"):
#         self.difficulty = difficulty

#         # In case CSV was empty, avoid errors
#         if not TRIVIA_QUESTIONS:
#             self.total_questions = 0
#             self.questions = []
#         else:
#             total = min(total_questions, len(TRIVIA_QUESTIONS))
#             self.total_questions = total
#             self.questions = random.sample(TRIVIA_QUESTIONS, total)

#         self.current_index = 0
#         self.score = 0

#     def current_question(self):
#         if self.current_index < self.total_questions:
#             return self.questions[self.current_index]
#         return None


# # Optional: small self-test when running this file directly
# if __name__ == "__main__":
#     print(f"Total trivia questions loaded from CSV: {len(TRIVIA_QUESTIONS)}")
#     if not TRIVIA_QUESTIONS:
#         print("No questions available. Check trivia_questions.csv.")
#     else:
#         session = TriviaSession(total_questions=10)
#         print(f"TriviaSession created with {session.total_questions} questions.")

import csv
import random
import os


def load_trivia_from_csv(filepath=None):
    if filepath is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        filepath = os.path.join(base_dir, "trivia_questions.csv")

    questions = []

    try:
        with open(filepath, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            required = [
                "question",
                "option_a",
                "option_b",
                "option_c",
                "option_d",
                "correct_index"
            ]

            if not all(col in reader.fieldnames for col in required):
                print("⚠ Trivia CSV missing required columns.")
                return []

            for row in reader:
                questions.append({
                    "question": row["question"].strip(),
                    "options": [
                        row["option_a"].strip(),
                        row["option_b"].strip(),
                        row["option_c"].strip(),
                        row["option_d"].strip()
                    ],
                    "correct_index": int(row["correct_index"])
                })

    except FileNotFoundError:
        print("⚠ Trivia CSV not found. No trivia questions loaded.")

    return questions


TRIVIA_QUESTIONS = load_trivia_from_csv()


class TriviaSession:
    def __init__(self, total_questions=10):
        if not TRIVIA_QUESTIONS:
            self.questions = []
            self.total_questions = 0
        else:
            self.questions = random.sample(
                TRIVIA_QUESTIONS,
                min(total_questions, len(TRIVIA_QUESTIONS))
            )
            self.total_questions = len(self.questions)

        self.current_index = 0
        self.score = 0

    def current_question(self):
        if self.current_index < self.total_questions:
            return self.questions[self.current_index]
        return None

    def answer(self, answer_index):
        q = self.current_question()
        if not q:
            return None, None

        correct = answer_index == q["correct_index"]
        correct_text = q["options"][q["correct_index"]]

        if correct:
            self.score += 1

        self.current_index += 1
        return correct, correct_text

    def progress_percent(self):
        if self.total_questions == 0:
            return 0
        return round(self.current_index * 100 / self.total_questions)

    def progress_bar(self):
        filled = int(self.progress_percent() / 10)
        return "█" * filled + "░" * (10 - filled)
