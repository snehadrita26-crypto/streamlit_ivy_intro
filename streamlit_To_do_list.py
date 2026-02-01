import streamlit as st
st.title("Simple To-Do List")

# Set the title of the app
st.title("Simple To-Do List")

# Create a list to store tasks
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Text input to enter a task
task = st.text_input("Enter a task")

# Button to add task
if st.button("Add Task"):
    if task:
        st.session_state.tasks.append(task)
        st.success("Task added successfully!")

# Display all tasks
st.subheader("Your Tasks")
for i, t in enumerate(st.session_state.tasks, start=1):
    st.write(f"{i}. {t}")
