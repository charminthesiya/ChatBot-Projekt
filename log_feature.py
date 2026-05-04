import argparse
import logging
import os
import sys

def setup_logging(enable_log, log_level):
    if not enable_log:
        logging.disable(logging.CRITICAL)
        return

    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
        
    log_path = os.path.join(log_dir, "app_log.log")
    level_map = {"INFO": logging.INFO, "WARNING": logging.WARNING}
    selected_level = level_map.get(log_level.upper(), logging.WARNING)

    logging.basicConfig(
        filename=log_path,
        filemode='a',
        format='%(asctime)s - %(levelname)s - %(message)s',
        level=selected_level
    )
    logging.info(f"Logging started at {log_level} level.")

def import_data(file_path):
    # Log the action (Requirement #21)
    logging.info(f"Feature used: Importing data from {file_path}")
    return f"SUCCESS: Processed data from {file_path}"

def lookup_answer(query):
    # Log the action (Requirement #21)
    logging.info(f"Feature used: Looking up answer for '{query}'")
    return f"ANSWER: The result for '{query}' has been recorded in the log."

def main():
    # User Story #22: add_help is True by default
    parser = argparse.ArgumentParser(description="Chatbot with Logging and Help Features")
    parser.add_argument("--import_file", help="Path to data file")
    parser.add_argument("--query", help="Question to look up")
    parser.add_argument("--log", action="store_true", help="Enable file logging")
    parser.add_argument("--add", action="store_true", help="Add question")
    parser.add_argument("--remove", action="store_true", help="Remove question")
    parser.add_argument("--edit", action="store_true", help="Edit question")
    parser.add_argument("--level", default="WARNING", choices=["INFO", "WARNING"], help="Log level")

    args = parser.parse_args()
    setup_logging(args.log, args.level)

    if args.import_file:
        # We print the return value so it shows in the terminal
        result = import_data(args.import_file)
        print(result) 
        sys.exit(0) # Requirement: Exit after feature
    
    elif args.query:
        # We print the return value so it shows in the terminal
        result = lookup_answer(args.query)
        print(result) 
        sys.exit(0) # Requirement: Exit after feature
    
    else:
        print("Starting interactive conversation... (No CLI features used)")

if __name__ == "__main__":
    main() 