import argparse
from qa_manager import QAManager


def main():
    parser = argparse.ArgumentParser(description="Q&A Manager")

    # debugging
    parser.add_argument("--debug", action="store_true")

    # Task 16: list questions
    parser.add_argument("--list", action="store_true")

    # Task 17–18: add, remove, edit
    parser.add_argument("--add", action="store_true")
    parser.add_argument("--remove", action="store_true")
    parser.add_argument("--edit", action="store_true")

    parser.add_argument("--question", type=str)
    parser.add_argument("--answer", type=str)
    parser.add_argument("--old-question", type=str)
    parser.add_argument("--new-question", type=str)
    parser.add_argument("--new-answer", type=str)

    # Task 19: import CSV
    parser.add_argument("--import-csv", type=str)

    args = parser.parse_args()
    qa = QAManager()

    if args.list:
        qa.list_questions()

    elif args.add:
        if not args.question or not args.answer:
            print("Missing --question or --answer")
        else:
            qa.add_question(args.question, args.answer)

    elif args.remove:
        if not args.question:
            print("Missing --question")
        else:
            qa.remove_question(args.question)

    elif args.edit:
        if not args.old_question or not args.new_question or not args.new_answer:
            print("Missing edit parameters")
        else:
            qa.edit_question(args.old_question, args.new_question, args.new_answer)

    elif args.import_csv:
        qa.import_csv(args.import_csv)

    else:
        print("No action provided. Use --list, --add, --remove, --edit, --import-csv")


if __name__ == "__main__":
    
    main()
    
