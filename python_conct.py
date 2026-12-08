""" MYSQL CONNECTIVITY"""

# mysql-connector-python
import mysql.connector

connector = mysql.connector.connect(

            host="localhost",
            user="root",
            password="root",
            database="sample"
)
if connector.is_connected():
    
    print("mysql is connected with sucessfully")       
cursor = connector.cursor()
# cursor.execute("select * from sample")    
# rows = cursor.fetchall()
# # print(rows) - print all records as list 
# for i in rows:    
#     print(i)
cursor.execute("select location,count(*)from sample group by location;")
rows = cursor.fetchall()
for i in rows:
    
    print(i)        
cursor.close()
connector.close()    