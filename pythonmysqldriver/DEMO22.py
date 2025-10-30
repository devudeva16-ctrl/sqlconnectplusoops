import mysql.connector

dbobj=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Mybro@1989'
)
#dbcursor is an object that allow us to execute sql queries
dbcursor=dbobj.cursor()
dbcursor.execute("show databases")
for db in dbcursor:
    print(db)