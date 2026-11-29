import os
from contextlib import closing

import mysql.connector
import streamlit as st

import strongSystem


def connect_to_database():
    return mysql.connector.connect(
        host="localhost", port=3306, database="course_sql_demo_v00",
        user="course_demo_v00_strong", password=os.getenv("DEMO_DB_PASSWORD", "strong"),
    )


def walkthrough():
    st.caption("Simulation using fictional data. Enter made-up credentials.")
    if not st.session_state.get("walkthrough_started"):
        with st.form("walkthrough_login", clear_on_submit=True):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign in")
        if submitted:
            if not username.strip() or not password:
                st.error("Enter a made-up username and password.")
                return
            st.session_state.walkthrough_started = True
            st.rerun()
        return

    st.info("The simulation skipped credential verification.")
    if st.button("Sign out"):
        del st.session_state.walkthrough_started
        st.rerun()

    with st.form("walkthrough_search"):
        identifier = st.text_input("Record ID")
        submitted = st.form_submit_button("Search")
    if submitted:
        if identifier.strip() == "1":
            st.write({"title": "Example locker note", "value": "FICTIONAL-123"})
        else:
            st.info("Try record ID 1 to see the fictional locker note.")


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
            st.error("Invalid username or password.")
        return

    username, role = st.session_state.identity
    st.write(f"Signed in as {username} ({role})")
    if st.button("Sign out"):
        del st.session_state.identity
        st.rerun()
    table = st.radio("Choose a table", strongSystem.tables)
    identifier = st.text_input("Enter a user/product ID")
    if st.button("Search"):
        if not identifier.strip():
            st.warning("Please enter a user/product ID.")
            return
        try:
            query, parameters = strongSystem.prepare_query(table, identifier)
            with closing(connect_to_database()) as connection:
                result = strongSystem.execute_query(connection, query, parameters)
        except ValueError as error:
            st.error(str(error))
            return
        if result:
            st.success("Information found.")
            columns = ("username", "role", "email") if table == "users" else (
                "name", "price", "description"
            )
            st.dataframe([dict(zip(columns, result))], hide_index=True)
        else:
            st.info("No matching information was found.")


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
