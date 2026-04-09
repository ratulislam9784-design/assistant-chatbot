import streamlit as st


st.title("My AI Chatbot 🤖")


responses = {
    "what is ai": "AI means Artificial Intelligence 🤖",
    "who are you": "I'm your friendly chatbot!",
    "who is ratul": "The genius developer who created me!",
    "can you help": "Of course! What do you need?",
    "are you smart": "I'm learning more every day 🧠",
    "tell me something": "You're doing great learning coding 🔥",
    "i am sad": "I'm here for you ❤️",
    "i am happy": "That's awesome 😊",
    "bye": "Goodbye! 👋"
}


user_input = st.chat_input("Say something to the bot...")

if user_input:
    found = False
    query = user_input.lower()

    for key in responses:
        if key in query:
            st.info(f"Bot: {responses[key]}")
            found = True
            break

    if not found:
        st.warning("Bot: I'm still learning! Try asking something else. 🤔")
