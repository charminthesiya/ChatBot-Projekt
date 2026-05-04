
# import argparse
# import datetime
# import sys
# import random
# import csv
# from trivia_game import TriviaSession




# def get_current_time():
#     now = datetime.datetime.now()
#     return now.strftime("%H:%M:%S")


# def normalize_question(text: str) -> str:          # - lower case , trim spaces,remove punctuation
#     if not text:
#         return ""
#     text = text.lower().strip()
#     while text and text[-1] in "?!.,;:":
#         text = text[:-1].strip()
#     return text


# def load_questions_from_file(filename):             #Load questions from TXT file. 
#     questions = {}
#     with open(filename, "r", encoding="utf-8") as file:
#         for line in file:
#             line = line.strip()
#             if not line or ":" not in line:
#                 continue

#             q_part, answers_text = line.split(":", 1)

#             # answers for this question group
#             answers_list = [a.strip() for a in answers_text.split("|") if a.strip()]
#             variants = [v for v in q_part.split("|") if v.strip()]
#             for v in variants:
#                 key = normalize_question(v)
#                 if key:
#                     questions[key] = answers_list

#     return questions

# # Load questions and answers from CSV file.
# def load_questions_from_csv(filepath):             
#     questions = {}
#     qa_count = 0

#     with open(filepath, "r", encoding="utf-8", newline="") as f:
#         reader = csv.reader(f)
#         for row in reader:
#             if not row:
#                 continue

#             # first column: question variants
#             variants_text = row[0].strip()
#             if not variants_text:
#                 continue

#             # next up to 4 columns: answers
#             answer_cells = row[1:5]  # take at most 4
#             answers_list = [c.strip() for c in answer_cells if c.strip()]

#             if not answers_list:
#                 continue  

#             variants = [v.strip() for v in variants_text.split("|") if v.strip()]
#             for v in variants:
#                 key = normalize_question(v)
#                 if key:
#                     questions[key] = answers_list

#             qa_count += 1

#     if qa_count < 10:
#         print("Error: CSV file must contain at least 10 Q&A rows.")
#         sys.exit(1)

#     return questions



# Number_of_questions = load_questions_from_file("number_of_questionNew.txt")


# def split_compound_questions(text):
#     text = text.strip()
#     lower = text.lower()

#     for g in ["hi", "hello", "hey"]:
#         prefix = g + " "
#         if lower.startswith(prefix):
#             text = text[len(prefix):].lstrip(" ,.!?")
#             lower = text.lower()
#             break

#     parts = [p.strip(" ,.!") for p in text.split("?") if p.strip(" ,.!")]

#     if len(parts) == 1:
#         for sep in [" and ", " or "]:
#             if sep in lower:
#                 parts = [p.strip(" ,.!") for p in lower.split(sep) if p.strip(" ,.!")]
#                 break

#     return parts


# def is_keyword(text: str) -> bool:
#     text = text.strip()
#     return " " not in text and text != ""


# def get_suggestions(keyword):
#     suggestions = []
#     key = normalize_question(keyword)
#     for q in Number_of_questions.keys():
#         if key in q:
#             suggestions.append(q)
#     return suggestions

# #Random Answer
# def get_response(question):
  
#     key = normalize_question(question)
#     if key in Number_of_questions:
#         answers = Number_of_questions[key]
#         return random.choice(answers)
#     return "Sorry, I don’t understand that question. Please try another one."

# def run_chatbot():
#     print(f"{get_current_time()} Chatbot: Hello!")
#     print(f"{get_current_time()} Chatbot: How can I help you?")

#     suggestions = None
#     mode = "chat"           # "chat" or "trivia"
#     trivia_session = None   # will hold TriviaSession when game is running

#     # ---------- helpers for trivia UI ----------

#     def score_percent():
#         if trivia_session is None or trivia_session.total_questions == 0:
#             return 0
#         return round(trivia_session.score * 100 / trivia_session.total_questions)

#     def progress_percent():
#         if trivia_session is None or trivia_session.total_questions == 0:
#             return 0
#         # progress based on questions answered so far
#         return round(trivia_session.current_index * 100 / trivia_session.total_questions)

#     def progress_bar(percent):
#         total_blocks = 10
#         filled = int(round(percent / 10))
#         if filled < 0:
#             filled = 0
#         if filled > total_blocks:
#             filled = total_blocks
#         return "█" * filled + "░" * (total_blocks - filled)

#     def print_trivia_summary():
#         """Game summary report at the end of the game."""
#         total = trivia_session.total_questions
#         attempted = trivia_session.current_index
#         correct = trivia_session.score
#         wrong = total - correct
#         s_perc = score_percent()
#         p_perc = progress_percent()
#         bar = progress_bar(p_perc)

#         print("════════════════════════════════════════")
#         print("🏁 TRIVIA GAME SUMMARY")
#         #print(f"Difficulty     : {trivia_session.difficulty}")
#         print(f"Total questions: {total}")
#         print(f"Attempted      : {attempted} / {total}")
#         print(f"Correct        : {correct}")
#         print(f"Wrong          : {wrong}")
#         print(f"Score          : {correct} / {total} ({s_perc}%)")
#         print(f"Progress       : [{bar}] {p_perc}%")
#         # simple performance comment
#         if s_perc >= 80:
#             remark = "Excellent performance! 🎉"
#         elif s_perc >= 50:
#             remark = "Good job, keep exploring our services! 🙂"
#         else:
#             remark = "Nice try! Play again to learn more. 💪"
#         print(f"Remark         : {remark}")
#         print("════════════════════════════════════════")
#         print("Returning to normal chat...")

#     # ---------------- main loop ----------------
#     while True:
#         user_input = input(f"{get_current_time()} You: ").strip()
#         user_lower = user_input.lower()

#         # Global exit
#         if user_lower == "bye":
#             print(f"{get_current_time()} Chatbot: Goodbye! Have a nice day.")
#             break

#         # =========================================
#         # TRIVIA MODE
#         # =========================================
#         if mode == "trivia":
#             # User types 'trivia' again to exit and see summary
#             if user_lower == "trivia":
#                 print_trivia_summary()
#                 mode = "chat"
#                 trivia_session = None
#                 continue

#             q = trivia_session.current_question()
#             if not q:
#                 # no more questions, show summary
#                 print_trivia_summary()
#                 mode = "chat"
#                 trivia_session = None
#                 continue

#             # parse answer
#             answer_index = None
#             if len(user_lower) == 1 and user_lower in ["a", "b", "c", "d"]:
#                 answer_index = ord(user_lower.upper()) - ord('A')
#             elif user_lower.isdigit():
#                 idx = int(user_lower) - 1
#                 if 0 <= idx < len(q["options"]):
#                     answer_index = idx

#             if answer_index is None or answer_index >= len(q["options"]):
#                 print("I didn't understand your answer. Please reply with A, B, C, or D (or 1–4).")
#                 continue

#             correct_index = q["correct_index"]
#             correct_letter = chr(ord('A') + correct_index)
#             correct_text = q["options"][correct_index]

#             # Check correctness & ALWAYS show correct answer
#             if answer_index == correct_index:
#                 trivia_session.score += 1
#                 print("✅ Well done! That is correct.")
#             else:
#                 chosen_letter = chr(ord('A') + answer_index)
#                 print("❌ Not quite!")
#                 print(f"You chose {chosen_letter}.")
#             print(f"✔ Correct answer: {correct_letter}) {correct_text}")

#             # mark this question as answered
#             trivia_session.current_index += 1

#             # all questions done?
#             if trivia_session.current_index >= trivia_session.total_questions:
#                 print_trivia_summary()
#                 mode = "chat"
#                 trivia_session = None
#                 continue
#             else:
#                 # next question
#                 next_q = trivia_session.current_question()
#                 s_perc = score_percent()
#                 p_perc = progress_percent()
#                 bar = progress_bar(p_perc)

#                 print("────────────────────────────────────────")
#                 print(
#                     f"Question {trivia_session.current_index + 1} "
#                     f"of {trivia_session.total_questions}    |    "
#                     f"Score: {trivia_session.score} / {trivia_session.total_questions} ({s_perc}%)"
#                 )
#                 print(f"[Progress: {bar} {p_perc}%]")
#                 #print(f"[Difficulty: {trivia_session.difficulty}]")
#                 print(f"❓ {next_q['question']}")
#                 for i, opt in enumerate(next_q["options"]):
#                     letter = chr(ord('A') + i)
#                     print(f"{letter}) {opt}")
#                 print("────────────────────────────────────────")
#                 print("👉 Your answer (A/B/C/D or 1–4):")
#                 continue

#         # =========================================
#         # CHAT MODE
#         # =========================================
#         if user_lower == "trivia":
#             # You can later let user choose difficulty; for now fixed:
#             trivia_session = TriviaSession(total_questions=10, difficulty="Standard")
#             mode = "trivia"

#             print("════════════════════════════════════════")
#             print("🎓  UNIVERSITY TRIVIA – GAME STARTED")
#             print("════════════════════════════════════════")
#             #print(f"📌 Difficulty: {trivia_session.difficulty}")
#             print(f"📌 You will be asked {trivia_session.total_questions} questions.")
#             print("📌 Answer using A / B / C / D or 1–4.")
#             print("📌 Type 'trivia' anytime to quit and see your summary.")
#             print("════════════════════════════════════════")

#             q = trivia_session.current_question()
#             if q:
#                 s_perc = score_percent()      # 0%
#                 p_perc = progress_percent()   # 0%
#                 bar = progress_bar(p_perc)

#                 print("────────────────────────────────────────")
#                 print(
#                     f"Question 1 of {trivia_session.total_questions}    |    "
#                     f"Score: 0 / {trivia_session.total_questions} ({s_perc}%)"
#                 )
#                 print(f"[Progress: {bar} {p_perc}%]")
#                 #print(f"[Difficulty: {trivia_session.difficulty}]")
#                 print(f"❓ {q['question']}")
#                 for i, opt in enumerate(q["options"]):
#                     letter = chr(ord('A') + i)
#                     print(f"{letter}) {opt}")
#                 print("────────────────────────────────────────")
#                 print("👉 Your answer (A/B/C/D or 1–4):")
#             else:
#                 print("No trivia questions available.")
#                 mode = "chat"
#                 trivia_session = None

#             continue  # skip normal chat logic

#         # ------------- existing suggestion logic -------------
#         if suggestions is not None:
#             user_text = user_input.strip().lower()
#             if user_text.isdigit():
#                 index = int(user_text) - 1
#                 if 0 <= index < len(suggestions):
#                     chosen_question = suggestions[index]
#                     answer = get_response(chosen_question)
#                     print(f"{get_current_time()} Chatbot: {answer}")
#                 else:
#                     print(f"{get_current_time()} Chatbot: Invalid number.")
#                 suggestions = None
#                 continue
#             else:
#                 suggestions = None

#         # ------------- existing compound question logic -------------
#         sub_questions = split_compound_questions(user_input)
#         if len(sub_questions) > 1:
#             answers = []
#             for sq in sub_questions:
#                 ans = get_response(sq)
#                 answers.append(ans)
#             print(f"{get_current_time()} Chatbot: Here are the answers:")
#             for i, ans in enumerate(answers, start=1):
#                 print(f"{get_current_time()} Chatbot: {i}. {ans}")
#             continue

#         # ------------- existing keyword/suggestion logic -------------
#         if is_keyword(user_lower):
#             suggestions = get_suggestions(user_lower)
#             if suggestions:
#                 print(f"{get_current_time()} Chatbot: Did you mean:")
#                 for i, q in enumerate(suggestions, 1):
#                     print(f"{get_current_time()} Chatbot: {i}. {q}")
#                 print(f"{get_current_time()} Chatbot: Please choose a number.")
#                 continue

#         # ------------- existing default response -------------
#         response = get_response(user_input)
#         print(f"{get_current_time()} Chatbot: {response}")


# def run_cli_mode(question):
#     print(f"{get_current_time()} Chatbot: {get_response(question)}")


# if __name__ == "__main__":
#     parser = argparse.ArgumentParser(description="Simple Chatbot Console App")
#     parser.add_argument("--question", type=str, help="Ask a question directly")
#     parser.add_argument(
#         "--import",
#         dest="do_import",
#         action="store_true",
#         help="Import Q&A from a CSV file"
#     )
#     parser.add_argument(
#         "--filetype",
#         type=str,
#         help="File type for import (use CSV)"
#     )
#     parser.add_argument(
#         "--filepath",
#         type=str,
#         help="Path to CSV file for import"
#     )

#     args = parser.parse_args()

#     if args.do_import:
#         if not args.filetype or args.filetype.lower() != "csv":
#             print(
#                 "Error: For import you must pass --filetype CSV "
#                 'for example: python main.py --import --filetype CSV --filepath data.csv'
#             )
#             sys.exit(1)
#         if not args.filepath:
#             print(
#                 "Error: For import you must pass --filepath path/to/file.csv "
#                 "together with --import."
#             )
#             sys.exit(1)

#         Number_of_questions = load_questions_from_csv(args.filepath)

    
#     if args.question:
#         run_cli_mode(args.question)
#         sys.exit(0)

#     run_chatbot()


import datetime
import random
import os
import sys

from trivia_game import TriviaSession


def get_current_time():
    return datetime.datetime.now().strftime("%H:%M:%S")


def normalize_question(text):
    if not text:
        return ""
    text = text.lower().strip()
    while text and text[-1] in "?!.,;:":
        text = text[:-1].strip()
    return text


def load_questions_from_file(filename=None):
    if filename is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        filename = os.path.join(base_dir, "number_of_questionNew.txt")

    questions = {}

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line or ":" not in line:
                    continue

                q_part, answers_text = line.split(":", 1)
                answers = [a.strip() for a in answers_text.split("|") if a.strip()]
                variants = [v.strip() for v in q_part.split("|") if v.strip()]

                for v in variants:
                    key = normalize_question(v)
                    if key:
                        questions[key] = answers

    except FileNotFoundError:
        print(f"TXT file not found: {filename}")
        sys.exit(1)

    return questions


Number_of_questions = load_questions_from_file()


def get_response(question):
    key = normalize_question(question)
    if key in Number_of_questions:
        return random.choice(Number_of_questions[key])
    return "Sorry, I don’t understand that question."


def run_trivia_mode():
    session = TriviaSession(total_questions=10)

    if session.total_questions == 0:
        print("Chatbot: Trivia not available.")
        return

    print("Trivia Game Started")
    print("Answer using A / B / C / D\n")

    while True:
        q = session.current_question()
        if not q:
            break

        bar = session.progress_bar()
        percent = session.progress_percent()

        print(f"Question {session.current_index + 1} / {session.total_questions}")
        print(f"[Progress: {bar} {percent}%]")
        print(q["question"])

        for i, opt in enumerate(q["options"]):
            print(f"{chr(65+i)}. {opt}")

        user = input("Your answer: ").strip().upper()
        if user not in ["A", "B", "C", "D"]:
            print("Invalid input.\n")
            continue

        correct, correct_text = session.answer(ord(user) - 65)

        if correct:
            print("Correct!\n")
        else:
            print(f"Wrong! Correct answer: {correct_text}\n")

    print("════════════════════════════")
    print("GAME FINISHED")
    print(f"Score: {session.score} / {session.total_questions}")
    print(f"Final Progress: [{session.progress_bar()}] 100%")
    print("════════════════════════════")


def run_cli_mode(question):
    print(f"{get_current_time()} Chatbot: {get_response(question)}")


def run_chatbot():
    print(f"{get_current_time()} Chatbot: Hello!")
    print(f"{get_current_time()} Chatbot: Type 'trivia' or ask a question.")
    print(f"{get_current_time()} Chatbot: Type 'bye' to exit.\n")

    while True:
        user = input(f"{get_current_time()} You: ").strip().lower()

        if user == "bye":
            print(f"{get_current_time()} Chatbot: Goodbye!")
            break

        if user == "trivia":
            run_trivia_mode()
            continue

        print(f"{get_current_time()} Chatbot: {get_response(user)}")
