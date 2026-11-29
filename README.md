# SQL Injection
ITIS 3200 Group Project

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

Prerequisite: Setup a MySQL Connection:

Make sure to set up MySQL on your device. Find more information at: https://dev.mysql.com/doc/refman/9.7/en/installing.html

For this demo, we used MySQL Workbench to handle the connection and database on our local computers. Find more
information at: https://dev.mysql.com/doc/workbench/en/wb-installing.html

Once you have set up MySQL, Workbench, and a localhost connection, you can create the demo database.
Follow the fresh-install or upgrade instructions below. To verify the product lookup, run [03_demo.sql](sql/03_demo.sql) with the strong database account.

Running the Demonstration: Use the following command instead of a normal Python command:

```
streamlit run code/main.py
```

[Project Proposal](docs/course_proposal.pdf)

[Project Code](code)

[MySQL Workbench SQL scripts](sql)

Final report pending.

## Authentication walkthrough

For a fresh database, run `sql/01_database.sql` and `sql/02_accounts.sql`.
For an existing demo database, run `sql/04_auth_upgrade.sql` as the database administrator.
The upgrade resets the existing seeded demo passwords and adds Everett. It grants the strong database account
read access to the hash column for password verification. Set `DEMO_DB_PASSWORD` if
your local strong database account uses a custom password.

In Strong System, sign in as `daniel`, `dev`, `everett`, or `nikhil`. Each local demo
password is the username followed by `-course-demo`. After signing in, you can
search users and products.
In Weak System, enter made-up credentials and choose Sign in. The simulation skips
credential verification. Search for record ID `1` to see the fictional locker note.
The walkthrough runs independently of MySQL and the strong-mode session.
