
import mysql.connector
from mysql.connector import Error


def get_db_connection():

    try:

        connection = mysql.connector.connect(

            host="localhost",

            user="root",

            password="Sumed@123",

            database="student_management"

        )

        return connection

    except Error as e:

        print("Database connection error:", e)

        return None
