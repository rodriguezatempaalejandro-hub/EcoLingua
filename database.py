import os, sqlite3
DATABASE_URL = os.environ.get("DATABASE_URL")

def conectar():
    if DATABASE_URL:
        import psycopg2
        return psycopg2.connect(DATABASE_URL)
    return sqlite3.connect("ecolingua.db")

def init_db():
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS puntos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            puntos INTEGER
        )
    """)
    con.commit()
    con.close()

def guardar_puntos(nombre, puntos):
    con = conectar()
    cur = con.cursor()
    sql = "INSERT INTO puntos (nombre, puntos) VALUES (%s, %s)" if DATABASE_URL else "INSERT INTO puntos (nombre, puntos) VALUES (?, ?)"
    cur.execute(sql, (nombre, puntos))
    con.commit()
    con.close()

def obtener_ranking():
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT nombre, puntos FROM puntos ORDER BY puntos DESC LIMIT 5")
    datos = cur.fetchall()
    con.close()
    return [{"nombre": n, "puntos": p} for n, p in datos]