import argparse
import datetime
import sys
import random
import csv


def get_current_time():
    now = datetime.datetime.now()
    return now.strftime("%H:%M:%S")


def normalize_question(text: str) -> str:          # - lower case , trim spaces,remove punctuation
    if not text:
        return ""
    text = text.lower().strip()
    while text and text[-1] in "?!.,;:":
        text = text[:-1].strip()
    return text


def load_questions_from_file(filename):             #Load questions from TXT file. 
    questions = {}
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or ":" not in line:
                continue

            q_part, answers_text = line.split(":", 1)

            # answers for this question group
            answers_list = [a.strip() for a in answers_text.split("|") if a.strip()]
            variants = [v for v in q_part.split("|") if v.strip()]
            for v in variants:
                key = normalize_question(v)
                if key:
                    questions[key] = answers_list

    return questions

# Load questions and answers from CSV file.
def load_questions_from_csv(filepath):             
    questions = {}
    qa_count = 0

    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue

            # first column: question variants
            variants_text = row[0].strip()
            if not variants_text:
                continue

            # next up to 4 columns: answers
            answer_cells = row[1:5]  # take at most 4
            answers_list = [c.strip() for c in answer_cells if c.strip()]

            if not answers_list:
                continue  

            variants = [v.strip() for v in variants_text.split("|") if v.strip()]
            for v in variants:
                key = normalize_question(v)
                if key:
                    questions[key] = answers_list

            qa_count += 1

    if qa_count < 10:
        print("Error: CSV file must contain at least 10 Q&A rows.")
        sys.exit(1)

    return questions



Number_of_questions = load_questions_from_file("number_of_question.txt")


def split_compound_questions(text):
    text = text.strip()
    lower = text.lower()

    for g in ["hi", "hello", "hey"]:
        prefix = g + " "
        if lower.startswith(prefix):
            text = text[len(prefix):].lstrip(" ,.!?")
            lower = text.lower()
            break

    parts = [p.strip(" ,.!") for p in text.split("?") if p.strip(" ,.!")]

    if len(parts) == 1:
        for sep in [" and ", " or "]:
            if sep in lower:
                parts = [p.strip(" ,.!") for p in lower.split(sep) if p.strip(" ,.!")]
                break

    return parts


def is_keyword(text: str) -> bool:
    text = text.strip()
    return " " not in text and text != ""


def get_suggestions(keyword):
    suggestions = []
    key = normalize_question(keyword)
    for q in Number_of_questions.keys():
        if key in q:
            suggestions.append(q)
    return suggestions

#Random Answer
def get_response(question):
  
    key = normalize_question(question)
    if key in Number_of_questions:
        answers = Number_of_questions[key]
        return random.choice(answers)
    return "Sorry, I don’t understand that question. Please try another one."


def run_chatbot():
    print(f"{get_current_time()} Chatbot: Hello!")
    print(f"{get_current_time()} Chatbot: How can I help you?")

    suggestions = None

    while True:
        user_input = input(f"{get_current_time()} You: ").strip()

        if user_input.lower() == "bye":
            print(f"{get_current_time()} Chatbot: Goodbye! Have a nice day.")
            break

        if suggestions is not None:
            user_text = user_input.strip().lower()
            if user_text.isdigit():
                index = int(user_text) - 1
                if 0 <= index < len(suggestions):
                    chosen_question = suggestions[index]
                    answer = get_response(chosen_question)
                    print(f"{get_current_time()} Chatbot: {answer}")
                else:
                    print(f"{get_current_time()} Chatbot: Invalid number.")
                suggestions = None
                continue
            else:
                suggestions = None

        sub_questions = split_compound_questions(user_input)
        if len(sub_questions) > 1:
            answers = []
            for sq in sub_questions:
                ans = get_response(sq)
                answers.append(ans)
            print(f"{get_current_time()} Chatbot: Here are the answers:")
            for i, ans in enumerate(answers, start=1):
                print(f"{get_current_time()} Chatbot: {i}. {ans}")
            continue

        user_lower = user_input.lower()

        if is_keyword(user_lower):
            suggestions = get_suggestions(user_lower)
            if suggestions:
                print(f"{get_current_time()} Chatbot: Did you mean:")
                for i, q in enumerate(suggestions, 1):
                    print(f"{get_current_time()} Chatbot: {i}. {q}")
                print(f"{get_current_time()} Chatbot: Please choose a number.")
                continue

        response = get_response(user_input)
        print(f"{get_current_time()} Chatbot: {response}")


def run_cli_mode(question):
    print(f"{get_current_time()} Chatbot: {get_response(question)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple Chatbot Console App")
    parser.add_argument("--question", type=str, help="Ask a question directly")
    parser.add_argument(
        "--import",
        dest="do_import",
        action="store_true",
        help="Import Q&A from a CSV file"
    )
    parser.add_argument(
        "--filetype",
        type=str,
        help="File type for import (use CSV)"
    )
    parser.add_argument(
        "--filepath",
        type=str,
        help="Path to CSV file for import"
    )

    args = parser.parse_args()

    if args.do_import:
        if not args.filetype or args.filetype.lower() != "csv":
            print(
                "Error: For import you must pass --filetype CSV "
                'for example: python main.py --import --filetype CSV --filepath data.csv'
            )
            sys.exit(1)
        if not args.filepath:
            print(
                "Error: For import you must pass --filepath path/to/file.csv "
                "together with --import."
            )
            sys.exit(1)

        Number_of_questions = load_questions_from_csv(args.filepath)

    
    if args.question:
        run_cli_mode(args.question)
        sys.exit(0)

    run_chatbot()


