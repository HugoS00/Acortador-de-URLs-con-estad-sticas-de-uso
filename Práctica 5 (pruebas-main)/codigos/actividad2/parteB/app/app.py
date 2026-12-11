import os
import time

import psycopg2
from flask import Flask

app = Flask(__name__)

DB_CONFIG = {
    # "db" es el nombre del servicio en docker-compose.yml;
    # el DNS interno de Docker lo traduce a la IP del contenedor de PostgreSQL.
    "host": os.getenv("DB_HOST", "db"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "practica5"),
    "user": os.getenv("DB_USER", "practica5"),
    "password": os.getenv("DB_PASSWORD", "practica5"),
}


def conectar(reintentos=10):
    """Conecta a PostgreSQL, reintentando mientras la base termina de arrancar."""
    for intento in range(1, reintentos + 1):
        try:
            return psycopg2.connect(**DB_CONFIG)
        except psycopg2.OperationalError:
            print(f"Base de datos no disponible (intento {intento}), reintentando...")
            time.sleep(2)
    raise RuntimeError("No se pudo conectar a la base de datos")


def inicializar():
    conn = conectar()
    with conn, conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS visitas (
                id SERIAL PRIMARY KEY,
                fecha TIMESTAMPTZ NOT NULL DEFAULT now()
            )
            """
        )
    conn.close()


@app.route("/")
def inicio():
    conn = conectar()
    # "with conn" confirma (commit) la transacción; después se cierra la conexión
    with conn, conn.cursor() as cur:
        cur.execute("INSERT INTO visitas DEFAULT VALUES")
        cur.execute("SELECT count(*) FROM visitas")
        total = cur.fetchone()[0]
        cur.execute("SELECT id, fecha FROM visitas ORDER BY id DESC LIMIT 5")
        ultimas = cur.fetchall()
        cur.execute("SELECT version()")
        version = cur.fetchone()[0].split(",")[0]
    conn.close()

    filas = "".join(
        f"<tr><td>{i}</td><td>{f:%Y-%m-%d %H:%M:%S} UTC</td></tr>" for i, f in ultimas
    )
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><title>Contador de visitas</title>
<style>
 body {{ font-family: Arial, sans-serif; background:#f4f6fb; color:#1d2a44; padding:2rem; }}
 .card {{ background:#fff; max-width:560px; margin:auto; padding:2rem; border-radius:12px;
          box-shadow:0 4px 18px rgba(0,0,0,.08); }}
 .num {{ font-size:3rem; color:#7a1f3d; font-weight:bold; }}
 table {{ border-collapse:collapse; width:100%; }} td,th {{ border-bottom:1px solid #ddd; padding:.4rem; text-align:left; }}
</style></head>
<body><div class="card">
 <h1>Contador de visitas</h1>
 <p>Aplicación Flask conectada a PostgreSQL mediante Docker Compose.</p>
 <p>Visitas registradas en la base de datos:</p>
 <p class="num">{total}</p>
 <h3>Últimas 5 visitas</h3>
 <table><tr><th>ID</th><th>Fecha</th></tr>{filas}</table>
 <p><small>Servidor de base de datos: {version} (host «{DB_CONFIG['host']}»)</small></p>
</div></body></html>"""


inicializar()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
