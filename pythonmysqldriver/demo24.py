# inserting values
import mysql.connector

dbobj=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Mybro@1989',
    database='Test2025'
)
dbcursor=dbobj.cursor()
insertQuery="Insert into testing(name,address) values(%s,%s)"#%s placeholder only
values=[('meenu','london'),
        ('devu','usa'),
        ('kithu','kochi')]

# dbcursor.execute(insertQuery,values)
dbcursor.executemany(insertQuery,values)#executemany for more than 1 values
dbobj.commit()
print(dbcursor.rowcount,'record inserted')#rowcount how many rows inserted