import pytest
from qa_manager import QAManager


def test_add_question(capsys):
    qa = QAManager()

    # First add
    qa.add_question("Q1?", "A1")
    captured = capsys.readouterr()
    assert "added" in captured.out.lower()

    # Duplicate add 
    qa.add_question("Q1?", "A1")
    captured = capsys.readouterr()
    assert "added" in captured.out.lower()


def test_remove_question(capsys):
    qa = QAManager()
    qa.add_question("Q1?", "A1")
    capsys.readouterr()

    qa.remove_question("Q1?")
    captured = capsys.readouterr()
    assert "removed" in captured.out.lower()


def test_edit_question(capsys):
    qa = QAManager()
    qa.add_question("Old?", "A1")
    capsys.readouterr()

    # 1) First edit = SUCCESS
    qa.edit_question("Old?", "New?", "A2")
    captured = capsys.readouterr()
    assert "updated" in captured.out.lower()

    # 2) Second edit = FAILURE 
    qa.edit_question("Old?", "New?", "A2")
    captured = capsys.readouterr()
    assert "not found" in captured.out.lower()


def test_csv_import_invalid_file(capsys):
    qa = QAManager()
    qa.import_csv("not_found.csv")
    captured = capsys.readouterr()
    assert "error" in captured.out.lower()


if __name__ == "__main__":
    pytest.main(["-v"])
