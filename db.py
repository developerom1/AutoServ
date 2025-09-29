import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('autoserv.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS customers (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    email TEXT,
                    phone TEXT
                )''')
    c.execute('''CREATE TABLE IF NOT EXISTS queries (
                    id INTEGER PRIMARY KEY,
                    customer_id INTEGER,
                    query_text TEXT,
                    timestamp TEXT,
                    status TEXT,
                    FOREIGN KEY (customer_id) REFERENCES customers (id)
                )''')
    c.execute('''CREATE TABLE IF NOT EXISTS appointments (
                    id INTEGER PRIMARY KEY,
                    customer_id INTEGER,
                    service_type TEXT,
                    date_time TEXT,
                    status TEXT,
                    FOREIGN KEY (customer_id) REFERENCES customers (id)
                )''')
    conn.commit()
    conn.close()

def register_query(customer_id, query_text):
    conn = sqlite3.connect('autoserv.db')
    c = conn.cursor()
    timestamp = datetime.now().isoformat()
    c.execute("INSERT INTO queries (customer_id, query_text, timestamp, status) VALUES (?, ?, ?, ?)",
              (customer_id, query_text, timestamp, 'open'))
    query_id = c.lastrowid
    conn.commit()
    conn.close()
    return query_id

def get_customer_by_email(email):
    conn = sqlite3.connect('autoserv.db')
    c = conn.cursor()
    c.execute("SELECT * FROM customers WHERE email = ?", (email,))
    customer = c.fetchone()
    conn.close()
    return customer

def create_customer(name, email, phone):
    conn = sqlite3.connect('autoserv.db')
    c = conn.cursor()
    c.execute("INSERT INTO customers (name, email, phone) VALUES (?, ?, ?)",
              (name, email, phone))
    customer_id = c.lastrowid
    conn.commit()
    conn.close()
    return customer_id

def book_appointment(customer_id, service_type, date_time):
    conn = sqlite3.connect('autoserv.db')
    c = conn.cursor()
    c.execute("INSERT INTO appointments (customer_id, service_type, date_time, status) VALUES (?, ?, ?, ?)",
              (customer_id, service_type, date_time, 'scheduled'))
    appointment_id = c.lastrowid
    conn.commit()
    conn.close()
    return appointment_id

def get_appointments(customer_id):
    conn = sqlite3.connect('autoserv.db')
    c = conn.cursor()
    c.execute("SELECT * FROM appointments WHERE customer_id = ?", (customer_id,))
    appointments = c.fetchall()
    conn.close()
    return appointments
