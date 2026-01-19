import sqlite3

def init_db():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    
    # Enable foreign keys for SQLite
    cursor.execute("PRAGMA foreign_keys = ON")
    
    # 1. Doctors Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            specialization TEXT
        )
    """)

    # 2. Patients Table
    # age is stored as TEXT to avoid conversion errors from Entry widgets
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age TEXT,
            gender TEXT,
            blood_group TEXT,
            contact TEXT,
            doctor_id INTEGER,
            FOREIGN KEY (doctor_id) REFERENCES doctors (id) ON DELETE SET NULL
        )
    """)
    
    # 3. Users Table
    cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password TEXT)")
    cursor.execute("INSERT OR IGNORE INTO users VALUES ('admin', 'password123')")
    
    # Seed doctors if empty so the dropdown isn't blank
    cursor.execute("SELECT COUNT(*) FROM doctors")
    if cursor.fetchone()[0] == 0:
        docs = [('Dr. Smith', 'Cardiology'), ('Dr. Sarah', 'Pediatrics'), ('Dr. Miller', 'General')]
        cursor.executemany("INSERT INTO doctors (name, specialization) VALUES (?, ?)", docs)

    conn.commit()
    conn.close()

def add_patient_to_db(name, age, gender, blood, contact, doc_id):
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    try:
        cursor.execute("""INSERT INTO patients (name, age, gender, blood_group, contact, doctor_id) 
                          VALUES (?, ?, ?, ?, ?, ?)""", (name, age, gender, blood, contact, doc_id))
        conn.commit()
    finally:
        conn.close()

def get_all_patients(search_query=""):
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    
    # Base query to join patients with their assigned doctor names
    base_query = """
        SELECT p.id, p.name, p.age, p.gender, p.blood_group, p.contact, d.name 
        FROM patients p 
        LEFT JOIN doctors d ON p.doctor_id = d.id
    """
    
    if search_query:
        query = base_query + " WHERE p.name LIKE ? OR d.name LIKE ? OR p.contact LIKE ?"
        cursor.execute(query, (f'%{search_query}%', f'%{search_query}%', f'%{search_query}%'))
    else:
        cursor.execute(base_query)
        
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_doctors_list():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, specialization FROM doctors")
    rows = cursor.fetchall()
    conn.close()
    return rows

def verify_user(username, password):
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user

def delete_patient_from_db(p_id):
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE id=?", (p_id,))
    conn.commit()
    conn.close()


def add_doctor_to_db(name, specialization):
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO doctors (name, specialization) VALUES (?, ?)", (name, specialization))
    conn.commit()
    conn.close()

def delete_doctor_from_db(doc_id):
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    # Note: Patients assigned to this doctor will now show 'None' in the table
    cursor.execute("DELETE FROM doctors WHERE id=?", (doc_id,))
    conn.commit()
    conn.close()