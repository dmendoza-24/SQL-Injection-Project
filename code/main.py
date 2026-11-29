import logging
import os
from contextlib import closing

import mysql.connector
import streamlit as st

import strongSystem


audit = logging.getLogger("course_demo.audit")


def connect_to_database():
    return mysql.connector.connect(
        host="localhost", port=3306, database="course_sql_demo_v00",
        user="course_demo_v00_strong", password=os.getenv("DEMO_DB_PASSWORD", "strong"),
    )


def walkthrough():
    st.caption("Scripted example using fictional data")
    if st.button("Simulate skipped credential check"):
        st.session_state.demo_step = 1
    if st.session_state.get("demo_step", 0) >= 1:
        st.info("The simulated app granted access without checking credentials.")
        if st.button("Show simulated private record"):
            st.session_state.demo_step = 2
    if st.session_state.get("demo_step") == 2:
        st.write({"title": "Example locker note", "value": "FICTIONAL-123"})


def strong_system():
    if "identity" not in st.session_state:
        with st.form("login", clear_on_submit=True):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign in")
        if submitted:
            with closing(connect_to_database()) as connection:
                identity = strongSystem.authenticate(connection, username, password)
            if identity:
                st.session_state.identity = identity
                st.rerun()
            audit.warning("Login rejected")
            st.error("Invalid username or password.")
        return

    username, role = st.session_state.identity
    st.write(f"Signed in as {username} ({role})")
    if st.button("Sign out"):
        del st.session_state.identity
        st.rerun()
    tables = ["users", "products"]
    if role == "admin":
        tables.append("private_records")
    table = st.radio("Choose a table", tables)
    identifier = st.text_input("Record ID")
    if st.button("Search"):
        try:
            with closing(connect_to_database()) as connection:
                rows = strongSystem.search(connection, role, table, identifier)
        except (ValueError, PermissionError):
            audit.warning("Record lookup rejected")
            st.error("Invalid lookup.")
            return
        if rows:
            st.dataframe(rows, hide_index=True)
        else:
            st.info("No matching record.")


def main():
    st.title("SQL Injection Demo")
    if st.radio("Choose a system", ["Weak System", "Strong System"]) == "Weak System":
        walkthrough()
        return
    try:
        strong_system()
    except mysql.connector.Error:
        st.error("The database is unavailable. Check the local database setup.")


if __name__ == "__main__":
    main()
