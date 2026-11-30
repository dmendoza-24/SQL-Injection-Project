# SQL Injection and Remediation Demonstration
ITIS 3200 Group Project - Team 3 - Fall 2026

Professor: Jian Xiang

Topic: SQL Injection Remediation for a Given Vulnerable Query Layer

Domain: Web Security

Group Members:
- Daniel Mendoza (dmendo11@charlotte.edu)
- Dev Patel (dpate217@charlotte.edu)
- Everett Pohl (epohl@charlotte.edu)
- Nikhil Vundela (nvundela@charlotte.edu)

Prerequisite: Install the Python/SQL Connector and Streamlit packages:

```
pip install mysql-connector-python
pip install streamlit
```

Prerequisite: Set Up a MySQL Connection and Database:

Make sure to set up MySQL on your device. Find more information at:
https://dev.mysql.com/doc/refman/9.7/en/installing.html

For this demo, we used MySQL Workbench to handle the connection and database on our local computers. Find more
information at: https://dev.mysql.com/doc/workbench/en/wb-installing.html

Once you have set up MySQL, Workbench, and a localhost connection, you can create the demo database.
Follow the fresh-install or upgrade instructions below:

For a fresh database, run `sql/01_database.sql` followed by `sql/02_accounts.sql`. These can be done in
MySQL Workbench. For an existing demo database, or after running the previous two, run `sql/04_auth_upgrade.sql`.
The upgrade resets the existing seeded demo passwords and adds Everett. It grants the strong database account
read access to the hash column for password verification. To verify the product lookup, run `sql/03_demo.sql`
with the strong database account. Set `DEMO_DB_PASSWORD` as an environment variable if your local strong database
account uses a custom password.

Both systems use the same local demo accounts (`daniel`, `dev`, `everett`, and `nikhil`).
Each password is the username followed by `-course-demo`. After signing in, you can
search users and products. In Products, record ID `1` returns Notebook.

Running the Demonstration: Use the following command instead of a normal Python command:

```
streamlit run code/main.py
```

If you want some examples of user input to try in the demonstration, refer to Section 4, Failure Case
Analysis, in our Final Report document (found at the bottom of this README).

[Project Proposal](docs/project_proposal.pdf)

[Project Python Code](code)

[MySQL Scripts](sql)

[Project Final Report](docs/project_report.pdf)
