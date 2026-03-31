import sqlite3
from datetime import datetime

DB_NAME = "medilink.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Vitals table
    c.execute('''CREATE TABLE IF NOT EXISTS vitals
                 (id INTEGER PRIMARY KEY, date TEXT, time TEXT, 
                  systolic INTEGER, diastolic INTEGER, 
                  heart_rate INTEGER, weight REAL, 
                  notes TEXT)''')
    
    # Medications table
    c.execute('''CREATE TABLE IF NOT EXISTS medications
                 (id INTEGER PRIMARY KEY, name TEXT, dosage TEXT, 
                  frequency TEXT, time TEXT, active BOOLEAN)''')
    
    # Symptom logs table
    c.execute('''CREATE TABLE IF NOT EXISTS symptoms
                 (id INTEGER PRIMARY KEY, date TEXT, symptom TEXT, 
                  severity INTEGER, notes TEXT)''')
    
    conn.commit()
    conn.close()

def add_vital(systolic, diastolic, heart_rate, weight, notes=""):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    now = datetime.now()
    c.execute("INSERT INTO vitals (date, time, systolic, diastolic, heart_rate, weight, notes) VALUES (?, ?, ?, ?, ?, ?, ?)",
              (now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S"), systolic, diastolic, heart_rate, weight, notes))
    conn.commit()
    conn.close()

def get_vitals():
    conn = sqlite3.connect(DB_NAME)
    import pandas as pd
    df = pd.read_sql_query("SELECT * FROM vitals ORDER BY date DESC, time DESC", conn)
    conn.close()
    return df

def add_medication(name, dosage, frequency, time):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO medications (name, dosage, frequency, time, active) VALUES (?, ?, ?, ?, 1)",
              (name, dosage, frequency, time))
    conn.commit()
    conn.close()

def get_medications():
    conn = sqlite3.connect(DB_NAME)
    import pandas as pd
    df = pd.read_sql_query("SELECT * FROM medications WHERE active=1", conn)
    conn.close()
    return df

def add_symptom(symptom, severity, notes=""):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    now = datetime.now()
    c.execute("INSERT INTO symptoms (date, symptom, severity, notes) VALUES (?, ?, ?, ?)",
              (now.strftime("%Y-%m-%d"), symptom, severity, notes))
    conn.commit()
    conn.close()

def get_symptoms():
    conn = sqlite3.connect(DB_NAME)
    import pandas as pd
    df = pd.read_sql_query("SELECT * FROM symptoms ORDER BY date DESC", conn)
    conn.close()
    return df

if __name__ == "__main__":
    init_db()
