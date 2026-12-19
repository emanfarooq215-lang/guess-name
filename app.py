import random
import streamlit as st

st.set_page_config(page_title="Number Guessing Game", page_icon="🎯", layout="centered")

DIFFICULTIES = {
    "Easy (1–50, 10 tries)": (1, 50, 10),
    "Medium (1–100, 7 tries)": (1, 100, 7),
    "Hard (1–500, 9 tries)": (1, 500, 9),
}


def start_new_game(difficulty_label: str) -> None:
    low, high, max_attempts = DIFFICULTIES[difficulty_label]
    st.session_state.difficulty = difficulty_label
    st.session_state.low = low
    st.session_state.high = high
    st.session_state.max_attempts = max_attempts
    st.session_state.secret = random.randint(low, high)
    st.session_state.attempts_used = 0
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.won = False
    st.session_state.feedback = f"Pick a number between **{low}** and **{high}**."


if "secret" not in st.session_state:
    start_new_game("Medium (1–100, 7 tries)")

st.title("🎯 Number Guessing Game")

selected_difficulty = st.selectbox(
    "Difficulty",
    options=list(DIFFICULTIES.keys()),
    index=list(DIFFICULTIES.keys()).index(st.session_state.difficulty),
)
if selected_difficulty != st.session_state.difficulty:
    start_new_game(selected_difficulty)
    st.rerun()

remaining = st.session_state.max_attempts - st.session_state.attempts_used
col1, col2, col3 = st.columns(3)
col1.metric("Range", f"{st.session_state.low}–{st.session_state.high}")
col2.metric("Attempts Used", f"{st.session_state.attempts_used}/{st.session_state.max_attempts}")
col3.metric("Remaining", remaining)

if st.session_state.won:
    st.success(st.session_state.feedback)
elif st.session_state.game_over:
    st.error(st.session_state.feedback)
else:
    st.info(st.session_state.feedback)

with st.form("guess_form", clear_on_submit=True):
    guess = st.number_input(
        "Your guess",
        min_value=st.session_state.low,
        max_value=st.session_state.high,
        step=1,
        disabled=st.session_state.game_over,
    )
    submitted = st.form_submit_button("Submit Guess", disabled=st.session_state.game_over)

if submitted and not st.session_state.game_over:
    st.session_state.attempts_used += 1
    secret = st.session_state.secret
    used = st.session_state.attempts_used
    max_tries = st.session_state.max_attempts

    if guess == secret:
        st.session_state.won = True
        st.session_state.game_over = True
        st.session_state.feedback = f"🎉 Correct! The number was **{secret}**. You solved it in **{used}** {'try' if used == 1 else 'tries'}."
        st.session_state.history.append((guess, "Exact match!"))
    elif used >= max_tries:
        st.session_state.game_over = True
        st.session_state.feedback = f"Out of tries! The secret number was **{secret}**."
        st.session_state.history.append((guess, "Too high" if guess > secret else "Too low"))
    elif guess < secret:
        st.session_state.feedback = f"**{guess}** is too low. Try higher!"
        st.session_state.history.append((guess, "Too low"))
    else:
        st.session_state.feedback = f"**{guess}** is too high. Try lower!"
        st.session_state.history.append((guess, "Too high"))

    st.rerun()

if st.session_state.history:
    st.subheader("Guess History")
    for idx, (val, hint) in enumerate(reversed(st.session_state.history), start=1):
        turn_num = len(st.session_state.history) - idx + 1
        st.write(f"**#{turn_num}:** Guessed **{val}** — {hint}")

if st.button("Play Again", type="primary"):
    start_new_game(st.session_state.difficulty)
    st.rerun()
