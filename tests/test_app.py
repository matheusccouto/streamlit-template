"""Tests for the Streamlit application."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = (
    Path(__file__).resolve().parent.parent / "src" / "streamlit_template" / "app.py"
)


def test_app_renders_default_greeting() -> None:
    """App renders title and default greeting without exceptions."""
    at = AppTest.from_file(APP_PATH).run()
    assert not at.exception
    assert at.title[0].value == "Streamlit Template"
    assert at.markdown[0].value == "Hello, world!"


def test_app_updates_greeting_on_input() -> None:
    """Updating the name input updates the rendered greeting."""
    at = AppTest.from_file(APP_PATH).run()
    at.text_input(key="name").set_value("Streamlit").run()
    assert not at.exception
    assert at.markdown[0].value == "Hello, Streamlit!"
