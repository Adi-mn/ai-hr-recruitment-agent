import sqlite3

conn = sqlite3.connect('recruitment.db')
cursor = conn.cursor()

# Check candidates
cursor.execute('SELECT id, first_name, last_name, email FROM candidates')
candidates = cursor.fetchall()
print('Candidates in database:', candidates)

# Check jobs
cursor.execute('SELECT id, title, department FROM jobs')
jobs = cursor.fetchall()
print('Jobs in database:', jobs)

conn.close()