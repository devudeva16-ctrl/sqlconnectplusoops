import mysql.connector

dbobj=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Mybro@1989',
    database='Test2025'
)
dbcursor=dbobj.cursor()
dbcursor.execute("create table testing(test_id int auto_increment primary key,name varchar(20),address varchar(20))")