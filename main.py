

# import sys
# import subprocess

# from weather_service import chatbot as weather_chatbot
# import questions_answers
# from questions_answers import (
#     get_current_time,
#     get_response,
#     split_compound_questions,
#     is_keyword,
# )

# # Path to csv_crud.py (same folder)
# CSV_CRUD_FILE = "csv_crud.py"


# def run_csv_crud():
#     """
#     Forward ALL --arguments to csv_crud.py
#     Example:
#       python main.py --list
#       python main.py --add --question "q" --answer "a"
#     """
#     cmd = [sys.executable, CSV_CRUD_FILE] + sys.argv[1:]
#     subprocess.run(cmd)
#     sys.exit(0)


# def main():

#     # -------------------------------------------------
#     # 1️⃣ ADMIN MODE → any command starting with "--"
#     # -------------------------------------------------
#     if len(sys.argv) > 1 and sys.argv[1].startswith("--"):
#         run_csv_crud()

#     # -------------------------------------------------
#     # 2️⃣ CHATBOT MODE
#     # -------------------------------------------------
#     print(f"{get_current_time()} Chatbot: Hello!")
#     print(f"{get_current_time()} Chatbot: How can I help you?")

#     while True:
#         user_input = input(f"{get_current_time()} You: ").strip()

#         if user_input.lower() == "bye":
#             print(f"{get_current_time()} Chatbot: Goodbye!")
#             break

#         # -----------------------------------
#         # Keyword → show suggestions (delegate)
#         # -----------------------------------
#         if is_keyword(user_input):
#             questions_answers.run_chatbot()
#             continue

#         # -----------------------------------
#         # Compound questions
#         # -----------------------------------
#         parts = split_compound_questions(user_input)
#         if len(parts) > 1:
#             for part in parts:
#                 ans = get_response(part)

#                 if "don’t understand" not in ans and "don't understand" not in ans:
#                     print(f"{get_current_time()} Chatbot: {ans}")
#                 else:
#                     weather_ans = weather_chatbot(part)
#                     if weather_ans and "I cannot give you this answer" not in weather_ans:
#                         print(f"{get_current_time()} Chatbot: {weather_ans}")
#                     else:
#                         print(f"{get_current_time()} Chatbot: {ans}")
#             continue

#         # -----------------------------------
#         # Single question (QA first)
#         # -----------------------------------
#         qa_answer = get_response(user_input)
#         if "don’t understand" not in qa_answer and "don't understand" not in qa_answer:
#             print(f"{get_current_time()} Chatbot: {qa_answer}")
#             continue

#         # -----------------------------------
#         # Weather / location fallback
#         # -----------------------------------
#         weather_response = weather_chatbot(user_input)
#         if weather_response and "I cannot give you this answer" not in weather_response:
#             print(f"{get_current_time()} Chatbot: {weather_response}")
#         else:
#             print(f"{get_current_time()} Chatbot: {qa_answer}")


# if __name__ == "__main__":
#     main()


import sys
import subprocess

from weather_service import chatbot as weather_chatbot
import questions_answers
from questions_answers import (
    get_current_time,
    get_response,
    split_compound_questions,
    is_keyword,
)

CSV_CRUD_FILE = "csv_crud.py"
LOG_FEATURE_FILE = "log_feature.py"


def forward_to(script_name):
    """
    Forward ALL CLI arguments to another script
    """
    cmd = [sys.executable, script_name] + sys.argv[1:]
    subprocess.run(cmd)
    sys.exit(0)


def main():

    # -------------------------------------------------
    # 1️⃣ LOGGING / HELP FEATURES
    # -------------------------------------------------
    LOG_FLAGS = {"--log", "--level", "--query", "--import_file", "--help"}
    if any(arg in LOG_FLAGS or arg.startswith("--level") for arg in sys.argv[1:]):
        forward_to(LOG_FEATURE_FILE)

    # -------------------------------------------------
    # 2️⃣ CSV CRUD FEATURES
    # -------------------------------------------------
    CSV_FLAGS = {
        "--list", "--add", "--remove", "--edit",
        "--question", "--answer", "--old-question",
        "--new-question", "--new-answer", "--import-csv", "--debug"
    }
    if any(arg in CSV_FLAGS for arg in sys.argv[1:]):
        forward_to(CSV_CRUD_FILE)

    # -------------------------------------------------
    # 3️⃣ CHATBOT MODE
    # -------------------------------------------------
    print(f"{get_current_time()} Chatbot: Hello!")
    print(f"{get_current_time()} Chatbot: How can I help you?")

    while True:
        user_input = input(f"{get_current_time()} You: ").strip()

        if user_input.lower() == "bye":
            print(f"{get_current_time()} Chatbot: Goodbye!")
            break

        # Keyword → suggestion mode (delegate fully)
        if is_keyword(user_input):
            questions_answers.run_chatbot()
            continue

        # Compound questions
        parts = split_compound_questions(user_input)
        if len(parts) > 1:
            for part in parts:
                ans = get_response(part)
                if "don’t understand" not in ans and "don't understand" not in ans:
                    print(f"{get_current_time()} Chatbot: {ans}")
                else:
                    weather_ans = weather_chatbot(part)
                    if weather_ans and "I cannot give you this answer" not in weather_ans:
                        print(f"{get_current_time()} Chatbot: {weather_ans}")
                    else:
                        print(f"{get_current_time()} Chatbot: {ans}")
            continue

        # Single question
        qa_answer = get_response(user_input)
        if "don’t understand" not in qa_answer and "don't understand" not in qa_answer:
            print(f"{get_current_time()} Chatbot: {qa_answer}")
            continue

        # Weather fallback
        weather_response = weather_chatbot(user_input)
        if weather_response and "I cannot give you this answer" not in weather_response:
            print(f"{get_current_time()} Chatbot: {weather_response}")
        else:
            print(f"{get_current_time()} Chatbot: {qa_answer}")


if __name__ == "__main__":
    main()
