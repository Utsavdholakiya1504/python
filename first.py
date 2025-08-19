import mysql.connector

mydb = mysql.connector.connect(
host="localhost",
user="root",
password="root",
auth_plugin='mysql_native_password',
port=3306,
database="demo",
)
db = mydb.cursor()
# db.execute("INSERT INTO `employee` (`name`,`email`,`password`) VALUES ('utsav12' , 'Utsav12@gmail.com' , 'Utsav123')")
# mydb.commit()



db.execute("SELECT * FROM employee")

for x in db.fetchall():
    print(x)



# db.execute("DELETE FROM employee WHERE id=2")
# mydb.commit()



# db.execute("UPDATE employee SET name='admin1' WHERE id=1")
# mydb.commit()