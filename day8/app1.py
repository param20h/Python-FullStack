import streamlit as st 

st.title("First Streamlit Web Page")

st.header("Welcome to streamlit")

st.subheader("This is Subheader")

st.write("This is regular text using st.write()")

st.text("This is plain text")

#input wids
name = st.text_input("Enter the name: ")
if name:
    st.write(f"Hello, {name}!")

age = st.slider("Select your age: ",0,100,25)
st.write(f"Your age is: {age}")

#button 
if st.button("Click me"):
    st.success("button CLicked")

#select box 
option = st.selectbox("Choose an option: ",["Option 1","Option 2","Option 3"])
st.write(f"you Selected: {option}")

#checkbox
if st.checkbox("Show/Hide"):
    st.write("Content is visible")

col1, col2 = st.columns(2)
with col1:
    st.write("Column 1")
with col2:
    st.write("Column 2")