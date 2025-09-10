import streamlit as st
from datetime import datetime

st.title("Streamlit Input Widgets Demo")
st.write("This app demonstrates common input widgets.")

# Text Input
name = st.text_input("Enter your name")
if name:
    st.write(f"Hello, **{name}**!")

# Text Area
message = st.text_area("Enter a message")
if message:
    st.write("Your message:")
    st.code(message)

# Number Input
age = st.number_input("Enter your age", min_value=0, max_value=120, step=1)
st.write(f"Your age is: {int(age)}")

# Date Input
birthday = st.date_input("Select your birthday")
st.write(f"Your birthday is: {birthday.strftime('%B %d, %Y')}")

# Time Input
wake_up_time = st.time_input("When do you usually wake up?", value=datetime.now().time())
st.write(f"You wake up at: {wake_up_time.strftime('%H:%M')}")

