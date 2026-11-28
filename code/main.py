import mysql.connector
import streamlit as st

import weakSystem
import strongSystem


def connect_to_database(system_choice: str):
    if system_choice == "Weak System":
        return mysql.connector.connect(
            host="localhost",
            port=3306,
            user="course_demo_v00_weak",
            password="weak",
            database="course_sql_demo_v00"
        )

    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="course_demo_v00_strong",
        password="strong",
        database="course_sql_demo_v00"
    )


def main():
    st.title("SQL Injection Demo")

    st.write(
        "Enter a username and password to compare how the weak and strong "
        "systems handle the same login information."
    )

    system_choice = st.radio(
        "Choose a system:",
        ["Weak System", "Strong System"]
    )

    username = st.text_input("Username:")
    password = st.text_input("Password:", type="password")

    if st.button("Login"):
        if username.strip() == "" or password.strip() == "":
            st.warning("Please enter a username and password.")
            return

        connection = None

        try:
            connection = connect_to_database(system_choice)

            if system_choice == "Weak System":
                query = weakSystem.prepare_query(username, password)
                results = weakSystem.execute_query(connection, query)
            else:
                query, parameters = strongSystem.prepare_query(
                    username,
                    password
                )
                results = strongSystem.execute_query(
                    connection,
                    query,
                    parameters
                )

            if results:
                st.success("Login successful.")

                st.dataframe(
                    results,
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.error("Incorrect username or password.")

        except ValueError as error:
            st.error(str(error))

        except mysql.connector.Error as error:
            st.error(f"Database error: {error}")

        finally:
            if connection is not None and connection.is_connected():
                connection.close()


if __name__ == "__main__":
    main()