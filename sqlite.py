import sqlite3

connection=sqlite3.connect("student.db")

cursor=connection.cursor()

table_info="""
Create  table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),SECTION VARCHAR(25));
"""
cursor.execute(table_info)

cursor.execute('''  Insert Into STUDENT values('Sanam','GENERATIVE ai','A') ''')
cursor.execute('''  Insert Into STUDENT values('Sankar','GENERATIVE ai','B') ''')
cursor.execute('''  Insert Into STUDENT values('Samrat','DATA SCIENCE ','C') ''')
cursor.execute('''  Insert Into STUDENT values('Saroj','GENERATIVE ai','A') ''')
cursor.execute('''  Insert Into STUDENT values('Saitan','DATA SCIENCE','B') ''')

print("The Inserted Record Are")
data=cursor.execute(''' Select * from STUDENT ''')
for row in data:
    print(row)

connection.commit()
connection.close()