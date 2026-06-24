import streamlit as st

st.set_page_config(
    page_title="Tharak Ram Portfolio",
    page_icon="👨‍💻",
    layout="wide"
)

# Header
st.title("👨‍💻 Tharak Ram")
st.subheader("B.Tech CSE (Data Science) Student")

st.divider()

# About Me & Career Goal
col1, col2 = st.columns(2)

with col1:
    st.info("""
### About Me

Final Year B.Tech CSE (Data Science) Student.

Currently learning Python and building projects.

Interested in Software Development and AI.
""")

with col2:
    st.success("""
### Career Goal

To become a Software Developer and build real-world applications.
""")

st.divider()

# Skills
st.header("🛠 Skills")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Python", "Learning")

with col2:
    st.metric("Problem Solving", "Basic")

with col3:
    st.metric("GitHub", "Basic")

st.divider()

# Projects
st.header("📂 Projects")

with st.container(border=True):
    st.subheader("🎯 Number Guessing Game")

    st.write(
        "An interactive Number Guessing Game built using Python and Streamlit."
    )

    st.markdown(
        "[🎮 Play Live Demo](https://tharak-number-guessing-game.streamlit.app/)"
    )

    st.markdown(
        "[🔗 View Source Code](https://github.com/Tharak27/number_guessing_game)"
    )

with st.container(border=True):
    st.subheader("🏧 ATM Simulator")

    st.write(
        "A Python-based ATM Simulator that allows users to check balance, deposit money and withdraw money."
    )

    st.markdown(
        "[🔗 View Source Code](https://github.com/Tharak27/Mini_Projects/blob/main/atm_simulator.py)"
    )

st.divider()

# Education
st.header("🎓 Education")

st.write("**Degree:** B.Tech")
st.write("**Branch:** CSE (Data Science)")
st.write("**University:** JNTUA")

st.divider()

# GitHub
st.header("🚀 GitHub")

st.markdown(
    "[🌐 Visit My GitHub Profile](https://github.com/Tharak27)"
)

st.divider()

# Footer
st.caption("Built with Python & Streamlit")