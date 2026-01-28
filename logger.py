from datetime import datetime
from database import get_connection,insert_log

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
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    insert_log(timestamp,type_action,action,etat_feu,scenario,id_voiture,x,y,vitesse)

