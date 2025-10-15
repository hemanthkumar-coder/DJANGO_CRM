import mysql.connector

dataBase = mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',
)

cursorObject = dataBase.cursor()

cursorObject.execute("Create Database crm_database")
print("All Done")