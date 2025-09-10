import streamlit as st

st.title("Streamlit Widgets Demo")
st.write("This app demonstrates basic Streamlit widgets.")

# Button
if st.button("Click Me"):
    st.success("Button clicked!")

# Checkbox
show_text = st.checkbox("Show hidden message")
if show_text:
    st.info("You checked the box!")

# Radio
choice = st.radio("Choose a color", ["Red", "Green", "Blue"])
st.write(f"You selected: {choice}")

# Selectbox
fruit = st.selectbox("Pick a fruit", ["Apple", "Banana", "Cherry"])
st.write(f"Your favorite fruit is: {fruit}")

# Multiselect
hobbies = st.multiselect("Select your hobbies", ["Reading", "Traveling", "Coding", "Gaming"])
st.write("You selected these hobbies:", hobbies)

# Slider
age = st.slider("Select your age", 0, 100, 25)
st.write(f"Your age: {age}")

# Select slider
mood = st.select_slider(
    "How are you feeling today?",
    options=["Sad", "Neutral", "Happy"],
    value="Neutral"
)
st.write(f"Your mood: {mood}")
