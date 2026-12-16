from flask import Flask, render_template, request, jsonify
import database

app = Flask(__name__)
database.init_db()

PREGUNTAS = [
    # HTML / CSS / INDEX
    {"q": "¿Qué es index.html?", "opts": ["El archivo principal de una web", "Una base de datos", "Un servidor"], "a": "El archivo principal de una web"},
    {"q": "¿Qué va dentro de <head>?", "opts": ["Título y link a CSS", "Imágenes y botones", "Solo texto"], "a": "Título y link a CSS"},
    {"q": "¿Qué va dentro de <body>?", "opts": ["Todo lo que se ve", "Solo el título", "La contraseña"], "a": "Todo lo que se ve"},
    {"q": "¿Cómo se pone una imagen?", "opts": ["<img src='foto.jpg'>", "<p>foto</p>", "<link>foto"], "a": "<img src='foto.jpg'>"},
    {"q": "¿Cómo se hace un enlace?", "opts": ["<a href='otra.html'>", "<img href>", "<div>link"], "a": "<a href='otra.html'>"},
    {"q": "¿Para qué sirve CSS?", "opts": ["Para dar diseño y colores", "Para guardar datos", "Para prender el servidor"], "a": "Para dar diseño y colores"},
    # SQLITE / GIT / RENDER
    {"q": "¿Qué es SQLite?", "opts": ["Base de datos en un archivo", "Un lenguaje de diseño", "Un servidor"], "a": "Base de datos en un archivo"},
    {"q": "¿Qué hace git add . ?", "opts": ["Prepara todos los archivos", "Borra el proyecto", "Prende el servidor"], "a": "Prepara todos los archivos"},
    {"q": "¿Qué hace git commit?", "opts": ["Guarda una versión", "Sube a Render", "Crea HTML"], "a": "Guarda una versión"},
    {"q": "¿Qué hace git push?", "opts": ["Sube a GitHub", "Baja archivos", "Crea CSS"], "a": "Sube a GitHub"},
    {"q": "¿Para qué sirve Render?", "opts": ["Publicar tu página en internet", "Editar fotos", "Crear Excel"], "a": "Publicar tu página en internet"},
    # NEON
    {"q": "¿Qué es Neon?", "opts": ["PostgreSQL en la nube", "Un editor de texto", "Un tipo de CSS"], "a": "PostgreSQL en la nube"},
    {"q": "¿En qué se diferencia Neon de SQLite?", "opts": ["Neon vive en la nube, SQLite en un archivo", "Son iguales", "Neon es solo HTML"], "a": "Neon vive en la nube, SQLite en un archivo"},
    {"q": "¿Qué te da Neon para conectarte?", "opts": ["URL con host, usuario y contraseña", "Solo un color", "Un archivo .jpg"], "a": "URL con host, usuario y contraseña"},
    {"q": "¿Por qué se usan juntos Neon y Render?", "opts": ["Render publica, Neon guarda datos", "No se usan juntos", "Son lo mismo"], "a": "Render publica, Neon guarda datos"},
    # JAVASCRIPT
    {"q": "¿Para qué sirve JavaScript?", "opts": ["Dar interactividad", "Solo para colores", "Para guardar fotos"], "a": "Dar interactividad"},
    {"q": "¿Cómo se muestra un mensaje en consola?", "opts": ["console.log('Hola')", "print('Hola')", "alert CSS"], "a": "console.log('Hola')"},
    {"q": "¿Cómo se crea una variable?", "opts": ["let nombre = 'Alejandro'", "variable ==", "<let>"], "a": "let nombre = 'Alejandro'"},
    {"q": "¿Qué hace document.getElementById('titulo')?", "opts": ["Busca el elemento con id titulo", "Crea una base de datos", "Borra la página"], "a": "Busca el elemento con id titulo"},
    {"q": "¿Qué es una función?", "opts": ["Bloque de código que hace una tarea", "Un color", "Un archivo"], "a": "Bloque de código que hace una tarea"},
    # FLASK
    {"q": "¿Qué es Flask?", "opts": ["Framework de Python para web", "Un tipo de base de datos", "Un navegador"], "a": "Framework de Python para web"},
    {"q": "¿Cómo se crea una ruta en Flask?", "opts": ["@app.route('/')", "<route>", "route = CSS"], "a": "@app.route('/')"},
    {"q": "¿Qué hace app.run()?", "opts": ["Prende el servidor", "Borra datos", "Cambia colores"], "a": "Prende el servidor"},
    {"q": "¿Para qué sirve render_template?", "opts": ["Mostrar un archivo HTML", "Crear CSS", "Borrar archivos"], "a": "Mostrar un archivo HTML"},
    {"q": "¿Cómo se conectan Flask y JavaScript?", "opts": ["Flask manda HTML y JS lo hace interactivo", "No se conectan", "Con una foto"], "a": "Flask manda HTML y JS lo hace interactivo"},
    # BILINGÜE
    {"q": "¿Cómo se dice 'Contraseña' en inglés?", "opts": ["Password", "Username", "Server"], "a": "Password"},
    {"q": "¿Cómo se dice 'Base de datos'?", "opts": ["Database", "Dashboard", "Download"], "a": "Database"},
    {"q": "¿Cómo se dice 'Guardar cambios'?", "opts": ["Save Changes", "Sign Out", "Upload File"], "a": "Save Changes"},
    {"q": "¿Cómo se dice 'Panel de control'?", "opts": ["Dashboard", "Profile", "Settings"], "a": "Dashboard"},
    {"q": "¿Cómo se dice 'Cerrar sesión'?", "opts": ["Sign Out", "Sign In", "Search"], "a": "Sign Out"},
    # COMPOSTA / QUÍMICA
    {"q": "¿Relación ideal C/N en composta?", "opts": ["30:1", "1:1", "100:1"], "a": "30:1"},
    {"q": "¿pH ideal de la composta?", "opts": ["6.5 - 7.5", "1 - 2", "12 - 14"], "a": "6.5 - 7.5"},
    {"q": "¿Qué produce la descomposición?", "opts": ["CO2 + Agua + Humus", "Solo plástico", "Solo hierro"], "a": "CO2 + Agua + Humus"},
    {"q": "¿Qué pasa sin oxígeno en la composta?", "opts": ["Huele feo, produce metano", "Se hace más bonita", "No pasa nada"], "a": "Huele feo, produce metano"},
    {"q": "¿Qué es el humus?", "opts": ["Abono con N, P, K", "Basura sin usar", "Un virus"], "a": "Abono con N, P, K"},
]

VOCABULARIO = [
    {"es": "Iniciar sesión", "en": "Sign In"},
    {"es": "Contraseña", "en": "Password"},
    {"es": "Base de datos", "en": "Database"},
    {"es": "Servidor", "en": "Server"},
    {"es": "Panel de control", "en": "Dashboard"},
    {"es": "Guardar cambios", "en": "Save Changes"},
]

@app.route("/")
def inicio():
    return render_template("index.html", vocab=VOCABULARIO, preguntas=PREGUNTAS)

@app.route("/api/puntos", methods=["POST"])
def guardar_puntos():
    d = request.get_json()
    database.guardar_puntos(d.get("nombre", "Alejandro Rodríguez Atempa"), d.get("puntos", 0))
    return jsonify({"ok": True})

@app.route("/api/ranking")
def ranking():
    return jsonify(database.obtener_ranking())

if __name__ == "__main__":
    app.run(debug=True)