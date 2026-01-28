import sqlite3
def get_connection():
    return sqlite3.connect("simulation.db")
def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        type_action TEXT,
        action TEXT,
        etat_feu TEXT,
        scenario TEXT,
        id_voiture INTEGER,
        position_x REAL,
        position_y REAL,
        vitesse REAL
    )
    """)
    conn.commit()
    conn.close()

def insert_log(timestamp, type_action, action,
               etat_feu, scenario,
               id_voiture, position_x, position_y, vitesse):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO logs (
            timestamp, type_action, action,
            etat_feu, scenario,
            id_voiture, position_x, position_y, vitesse
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        timestamp, type_action, action,
        etat_feu, scenario,
        id_voiture, position_x, position_y, vitesse
    ))

    conn.commit()
    conn.close()


def recuperer_logs(limit=20):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM logs ORDER BY id DESC LIMIT ?", (limit,))
    logs = cursor.fetchall()
    conn.close()
    return logs

def afficher_logs(limit=20):
    logs = recuperer_logs(limit)
    print("\n" + "="*135)
    print(f"{'ID':<5} {'Timestamp':<20} {'Type':<15} {'Action':<20} {'Feu':<10} {'Scénario':<10} {'Voiture':<8} {'X':<10} {'Y':<10} {'Vitesse':<10}")
    print("="*135)
    for log in reversed(logs):
        print(f"{log[0]:<5} {log[1]:<20} {log[2]:<15} {log[3]:<20} {str(log[4]):<10} {str(log[5]):<10} {str(log[6]):<8} {str(log[7]):<10} {str(log[8]):<10} {str(log[9]):<10}")
    print("="*135 + "\n")

def reinitialiser_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM logs")
    conn.commit()
    conn.close()