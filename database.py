import sqlite3

class Database:
    def __init__(self, db_name="hospital.db"):
        self.db_name = db_name
        self.initialize_database()
    
    def get_connection(self):
        return sqlite3.connect(self.db_name, check_same_thread=False)
    
    def initialize_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL CHECK(role IN ('admin', 'doctor', 'receptionist'))
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS patients (
                patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                contact TEXT NOT NULL,
                diagnosis TEXT NOT NULL,
                anonymized_name TEXT,
                anonymized_contact TEXT,
                date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS logs (
                log_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                role TEXT,
                action TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                details TEXT,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            default_users = [
                ('admin', 'admin123', 'admin'),
                ('Dr. Bob', 'doc123', 'doctor'),
                ('Alice_recep', 'rec123', 'receptionist')
            ]
            cursor.executemany('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', default_users)
        
        conn.commit()
        conn.close()
    
    def add_patient(self, name, contact, diagnosis):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO patients (name, contact, diagnosis) VALUES (?, ?, ?)',
            (name, contact, diagnosis)
        )
        patient_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return patient_id
    
    def get_all_patients(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM patients')
        patients = cursor.fetchall()
        conn.close()
        return patients
    
    def update_patient(self, patient_id, name, contact, diagnosis):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE patients SET name=?, contact=?, diagnosis=? WHERE patient_id=?',
            (name, contact, diagnosis, patient_id)
        )
        conn.commit()
        conn.close()
    
    def update_anonymized_data(self, patient_id, anon_name, anon_contact):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE patients SET anonymized_name=?, anonymized_contact=? WHERE patient_id=?',
            (anon_name, anon_contact, patient_id)
        )
        conn.commit()
        conn.close()
    
    def get_user_by_username(self, username):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username=?', (username,))
        user = cursor.fetchone()
        conn.close()
        return user
    
    def add_log(self, user_id, role, action, details=""):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO logs (user_id, role, action, details) VALUES (?, ?, ?, ?)',
            (user_id, role, action, details)
        )
        conn.commit()
        conn.close()
    
    def get_all_logs(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM logs ORDER BY timestamp DESC')
        logs = cursor.fetchall()
        conn.close()
        return logs
    
    def export_logs_csv(self):
        import csv
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM logs ORDER BY timestamp DESC')
        logs = cursor.fetchall()
        conn.close()
        
        with open('audit_logs.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['log_id', 'user_id', 'role', 'action', 'timestamp', 'details'])
            writer.writerows(logs)
        return 'audit_logs.csv'
