import streamlit as st
import random

st.title("Rock Paper Scissors")

# Initialize score
if "player_score" not in st.session_state:
    st.session_state.player_score = 0

if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0

choices = ["Rock", "Paper", "Scissors"]

st.write("Choose your move:")

col1, col2, col3 = st.columns(3)

player_choice = None

with col1:
    if st.button("Rock"):
        player_choice = "Rock"

with col2:
    if st.button("Paper"):
        player_choice = "Paper"

with col3:
    if st.button("Scissors"):
        player_choice = "Scissors"


if player_choice:
    computer_choice = random.choice(choices)

    st.write("You chose:", player_choice)
    st.write("Computer chose:", computer_choice)

    if player_choice == computer_choice:
        result = "It's a tie!"

    elif (
        (player_choice == "Rock" and computer_choice == "Scissors")
        or (player_choice == "Paper" and computer_choice == "Rock")
        or (player_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You win!"
        st.session_state.player_score += 1

    else:
        result = "Computer wins!"
        st.session_state.computer_score += 1

    st.subheader(result)

st.write("---")
st.write("Player Score:", st.session_state.player_score)
st.write("Computer Score:", st.session_state.computer_score)