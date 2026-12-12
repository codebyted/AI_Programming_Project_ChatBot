"""Run the notebook's chat loop with scripted input."""
import json
import time
from pathlib import Path

import pytest

NOTEBOOK = Path(__file__).resolve().parents[1] / "chat_bot_v2.ipynb"
CODE = "\n".join(
    "".join(cell["source"])
    for cell in json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]
    if cell["cell_type"] == "code"
)


@pytest.fixture
def chat(monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(tmp_path)  # course_bot_memory.json is written here
    monkeypatch.setattr(time, "sleep", lambda seconds: None)

    def run(*lines):
        feed = iter(lines)

        def fake_input(prompt=""):
            try:
                return next(feed)
            except StopIteration:
                raise EOFError  # the user closed the chat without "bye"

        monkeypatch.setattr("builtins.input", fake_input)
        try:
            exec(compile(CODE, str(NOTEBOOK), "exec"), {"__name__": "__main__"})
        except EOFError:
            pass
        return capsys.readouterr().out

    return run


def memory(tmp_path):
    return json.loads((tmp_path / "course_bot_memory.json").read_text(encoding="utf-8"))


def test_greeting(chat):
    assert "Hello there!" in chat("hi", "bye")


@pytest.mark.parametrize("question, expected", [
    ("who teaches this course", "taught by qualified lecturers"),   # "this" contains "hi"
    ("which topics are covered", "covers Machine Learning"),         # "which" contains "hi"
    ("what is machine learning about exams", "final exam"),          # "machine" contains "hi"
])
def test_words_inside_other_words_are_not_greetings(chat, question, expected):
    out = chat(question, "bye")

    assert expected in out
    assert "Hello there!" not in out


def test_example_is_not_an_exam_question(chat):
    out = chat("give me an example", "Here is one.", "bye")

    assert "final exam" not in out
    assert "Can you teach me" in out


def test_learned_answers_are_saved_without_bye(chat, tmp_path):
    chat("best ide for python", "VS Code")  # chat closed without "bye"

    assert memory(tmp_path) == {"questions": ["best ide for python"], "responses": ["VS Code"]}
    assert "VS Code" in chat("best ide for python", "bye")


def test_empty_input_and_empty_replies_are_not_learned(chat, tmp_path):
    out = chat("", "something new", "", "bye")

    assert "maybe next time" in out
    assert memory(tmp_path) == {"questions": [], "responses": []}
