import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM jobs")

data = cursor.fetchall()

print("\n JOBS TABLE \n")

print("ID\tTITLE\t\tCATEGORY\tSALARY\tCITY")

print("------------------------------------------------")

for row in data:

    print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4]}")

conn.close()