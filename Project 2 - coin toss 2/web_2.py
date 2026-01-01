import streamlit as st
from game_logic_2 import coin_toss

st.set_page_config(page_title="Coin Toss Game")

st.title("Flip the Coin!")

if "heads_total" not in st.session_state:
    st.session_state.heads_total = 0
if "tails_total" not in st.session_state:
    st.session_state.tails_total = 0
if "history" not in st.session_state:
    st.session_state.history = []
if "win_total" not in st.session_state:
    st.session_state.win_total = 0
if "lose_total" not in st.session_state:
    st.session_state.lose_total = 0

guess = st.radio("Pick a side:", ["heads", "tails"])

if st.button("Flip the Coin!"):
    result = coin_toss()

    st.session_state.history.append(result)

    if result == "heads":
        st.session_state.heads_total += 1
    else:
        st.session_state.tails_total += 1

    if guess == result:
        st.session_state.win_total += 1
        st.success(f" YOU WON! It landed on {result}")
    else:
        st.session_state.lose_total += 1
        st.error(f"Whoops, better luck next time. It landed on {result}")

st.subheader("TOTALLS")
st.write(f"Total Heads: {st.session_state.heads_total}")
st.write(f"Total Tails: {st.session_state.tails_total}")
st.write(f"Wins: {st.session_state.win_total}")
st.write(f"Losses: {st.session_state.lose_total}")

if st.session_state.history:
    st.subheader("Toss History")
    st.write(", ".join(st.session_state.history))

if st.button("Reset Game"):
    st.session_state.heads_total = 0
    st.session_state.tails_total = 0
    st.session_state.history = []
    st.session_state.win_total = 0
    st.session_state.lose_total = 0
    st.info("Game reset ✔")
