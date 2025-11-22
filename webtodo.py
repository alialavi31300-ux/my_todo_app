import streamlit as st
import functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions.write_todos(todos)


st.title('My Todo App')
st.subheader("This is my todo app.")
st.write("this app is to increase your productivity.")


for i, todo in enumerate(todos):
    checkbox_key = f"todo_{i}"
    checkbox = st.checkbox(todo, key=checkbox_key)
    if checkbox:
        todos.pop(i)
        functions.write_todos(todos)
        del st.session_state[checkbox_key]
        st.rerun()

st.text_input(label="", placeholder="Add new todo...", label_visibility="collapsed",
             on_change=add_todo, key='new_todo')






