
import mysql.connector


conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="studentdb"
    )



cursor = conn.cursor()

sql_single ="UPDATE studentss SET course=%s WHERE id =%s"
values_single =("Data Science",6)
cursor.execute(sql_single,values_single)
conn.commit()


cursor.close()
conn.close()





























d
