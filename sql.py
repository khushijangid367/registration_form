import sqlite3

# Connect to the SQLite database
conn = sqlite3.connect('registration.db')

# Create a cursor object
cursor = conn.cursor()

# Execute the query to select all data
cursor.execute('''
SELECT * FROM users
''')

# Fetch all the rows from the executed query
rows = cursor.fetchall()

# Check if there is data, then loop through and print each row
if rows:
    print("--- User Data ---")
    for row in rows:
        print(row)
else:
    print("The 'users' table is currently empty.")

# Close the connection
conn.close()