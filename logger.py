# logger.py
from datetime import datetime
from database import get_connection

def log_event(
    type_action,
    action,
    etat_feu=None,
    scenario=None,
    id_voiture=None,
    x=None,
    y=None,
    vitesse=None
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO logs (
        timestamp, type_action, action,
        etat_feu, scenario, id_voiture,
        position_x, position_y, vitesse
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        type_action,
        action,
        etat_feu,
        scenario,
        id_voiture,
        x,
        y,
        vitesse
    ))

    conn.commit()
    conn.close()
