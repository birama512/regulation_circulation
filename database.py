# database.py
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

def get_logs(limit=10):
    """Récupère les derniers logs de la base de données"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM logs ORDER BY id DESC LIMIT ?", (limit,))
    logs = cursor.fetchall()
    conn.close()
    return logs

def display_logs(limit=10):
    """Affiche les logs de manière lisible"""
    logs = get_logs(limit)
    print("\n" + "="*100)
    print(f"{'ID':<5} {'Timestamp':<20} {'Type':<15} {'Action':<20} {'Feu':<10} {'Scénario':<10} {'Voiture':<8} {'X':<10} {'Y':<10} {'Vitesse':<10}")
    print("="*100)
    for log in reversed(logs):  # Affiche du plus ancien au plus récent
        print(f"{log[0]:<5} {log[1]:<20} {log[2]:<15} {log[3]:<20} {str(log[4]):<10} {str(log[5]):<10} {str(log[6]):<8} {str(log[7]):<10} {str(log[8]):<10} {str(log[9]):<10}")
    print("="*100 + "\n")

def format_logs_for_display(limit=5):
    """Formate les logs pour affichage dans l'interface GUI"""
    logs = get_logs(limit)
    text = "LOGS (5 derniers):\n"
    for log in reversed(logs):
        text += f"{log[1][:8]} | {log[2]:<12} | {log[3]:<12}\n"
    return text

def reset_database():
    """Réinitialise la base de données (vide la table logs)"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM logs")
    conn.commit()
    conn.close()

def delete_database():
    """Supprime complètement la base de données"""
    import os
    if os.path.exists("simulation.db"):
        os.remove("simulation.db")
    create_table()
