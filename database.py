import mysql.connector
import Config
conn=mysql.connector.connect(host=Config.HOST,
                             user=Config.USER,
                             password=Config.PASSWORD,
                             database=Config.DATABASE)
cursor=conn.cursor()
cursor.execute("""create table if not exists users (
                             id int auto_increment primary key,
                             user_name varchar(50) unique,
                             password varchar(100))""")
cursor.execute("""create table if not exists expenses(
               id int auto_increment primary key,
               user_id int not null,
               amount decimal(10,2) not null,
               description varchar(100),
               category varchar(50) not null,
               expense_date TIMESTAMP default CURRENT_TIMESTAMP,
               INDEX(user_id),
               foreign key (user_id) REFERENCES users(id) ON DELETE CASCADE
               )""" )
