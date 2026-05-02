import psycopg2
from config import DB_CONFIG

# Деректер базасына қосылу функциясы
def get_connection():
    return psycopg2.connect(**DB_CONFIG)