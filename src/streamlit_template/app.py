"""Streamlit application entrypoint."""

import streamlit as st


def main() -> None:
    """Render the Streamlit application."""
    st.set_page_config(page_title="Streamlit Template")
    st.title("Streamlit Template")

    name = st.text_input("Name", value="world", key="name")
    st.write(f"Hello, {name}!")


if __name__ == "__main__":
    main()
