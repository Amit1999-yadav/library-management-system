import mysql.connector

def get_connection():

    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="@amit1999",
        database="library_db"
    )

    return con

class Seat:

    def __init__(self, seat_id, seat_number,
                 student_name, monthly_fee, status):

        self.seat_id = seat_id
        self.seat_number = seat_number
        self.student_name = student_name
        self.monthly_fee = monthly_fee
        self.status = status