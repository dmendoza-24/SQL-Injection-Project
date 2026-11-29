import os

import mysql.connector
import streamlit as st

import weakSystem
import strongSystem


def connect_to_database():
    return mysql.connector.connect(
        host="localhost", port=3306, database="course_sql_demo_v00",
        user="course_demo_v00_strong", password=os.getenv("DEMO_DB_PASSWORD", "strong"),
    )


def weak_system():
    if "identity" not in st.session_state:
        with st.form("login", clear_on_submit=True):
            username = st.text_input("Username")
            password = st.text_input("Password")
            submitted = st.form_submit_button("Sign in")
        if submitted:
            with connect_to_database() as connection:
                identity = weakSystem.authenticate(connection, username, password)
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
    table = st.radio("Choose a table", weakSystem.tables)
    identifier = st.text_input("Enter a user/product ID")
    if st.button("Search"):
        if not identifier.strip():
            st.warning("Please enter a user/product ID.")
            return
        try:
            query = weakSystem.prepare_query(table, identifier)
            with connect_to_database() as connection:
                result = weakSystem.execute_query(connection, query)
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


def strong_system():
    if "identity" not in st.session_state:
        with st.form("login", clear_on_submit=True):
            username = st.text_input("Username")
            password = st.text_input("Password")
            submitted = st.form_submit_button("Sign in")
        if submitted:
            with connect_to_database() as connection:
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
            with connect_to_database() as connection:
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
        # try:
        weak_system()
        # except mysql.connector.Error:
        #     st.error("The database is unavailable. Check the local database setup.")
        return
    try:
        strong_system()
    except mysql.connector.Error:
        st.error("The database is unavailable. Check the local database setup.")


if __name__ == "__main__":
    main()
