#python -m pip install mysql-connector-python

#####import the  mysql.connector library,which is used to connect to mysql database from python

import mysql.connector
#dbobj is the object that holds the connection to the sql 
dbobj=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Mybro@1989'
)
print(dbobj)