from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "1234",          # Tu contraseña real
    "database": "demo_nombre"
}

def guardar_mensaje(data):
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    sql = """
    INSERT INTO mensajes_contacto (nombre, email, asunto, mensaje, ip, user_agent)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    valores = (
        data["nombre"],
        data["email"],
        data["asunto"],
        data["mensaje"],
        data["ip"],
        data["user_agent"]
    )
    cur.execute(sql, valores)
    conn.commit()
    cur.close()
    conn.close()

def obtener_mensajes():
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    cur.execute("""
        SELECT nombre, email, asunto, mensaje, ip, user_agent, creado_en
        FROM mensajes_contacto
        ORDER BY creado_en DESC
        LIMIT 20
    """)
    filas = cur.fetchall()
    cur.close()
    conn.close()
    return filas

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        datos = {
            "nombre": request.form["nombre"],
            "email": request.form["email"],
            "asunto": request.form["asunto"],
            "mensaje": request.form["mensaje"],
            "ip": request.remote_addr,
            "user_agent": request.headers.get("User-Agent")
        }
        guardar_mensaje(datos)
        return redirect(url_for("index"))
    mensajes = obtener_mensajes()
    return render_template("form_contacto.html", mensajes=mensajes)

if __name__ == "__main__":
    app.run(debug=True)
