from flask import Flask, request, send_file, jsonify
import os

app = Flask(__name__)
CARPETA = "./archivos"
os.makedirs(CARPETA, exist_ok=True)

# Ver todos los archivos disponibles
@app.route("/")
def lista():
    archivos = os.listdir(CARPETA)
    return jsonify({"archivos": archivos})

# Bajar un archivo
@app.route("/get/<nombre>")
def get_archivo(nombre):
    ruta = os.path.join(CARPETA, nombre)
    if not os.path.exists(ruta):
        return jsonify({"error": "No existe"}), 404
    return send_file(ruta)

# Subir un archivo
@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "No hay archivo"}), 400
    f = request.files["file"]
    f.save(os.path.join(CARPETA, f.filename))
    return jsonify({"ok": True, "nombre": f.filename})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
