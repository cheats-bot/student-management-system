import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/students"

st.title("Student Management System")

if "message" in st.session_state:
    st.success(st.session_state.pop("message"))

try:
    response = requests.get(API_URL, timeout=5)
    response.raise_for_status()
    students = response.json()
except requests.RequestException:
    st.error("Cannot reach the API. Start it with: uvicorn main:app --reload")
    st.stop()

average = sum(s["marks"] for s in students) / len(students) if students else 0
col1, col2 = st.columns(2)
col1.metric("Total students", len(students))
col2.metric("Average marks", f"{average:.2f}")

st.subheader("Add student")
with st.form("add", clear_on_submit=True):
    name = st.text_input("Name", max_chars=100)
    marks = st.number_input("Marks (0 to 100)", 0.0, 100.0, step=1.0)
    if st.form_submit_button("Add student"):
        result = requests.post(API_URL, json={"name": name, "marks": marks}, timeout=5)
        if result.status_code == 201:
            st.session_state["message"] = f"Added {result.json()['name']}"
            st.rerun()
        else:
            st.error("Enter a name and marks between 0 and 100.")

st.subheader("All students")
if not students:
    st.info("No students yet. Add one above.")
    st.stop()

st.dataframe(students, hide_index=True, width="stretch")

st.subheader("Delete student")
labels = {s["id"]: f"{s['id']}: {s['name']}" for s in students}
student_id = st.selectbox("Student", list(labels), format_func=labels.get)
if st.button("Delete student"):
    result = requests.delete(f"{API_URL}/{student_id}", timeout=5)
    if result.ok:
        st.session_state["message"] = "Student deleted"
        st.rerun()
    else:
        st.error("Student not found. Refresh the page.")
