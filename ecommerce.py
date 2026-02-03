from flask import Flask, request, jsonify
import csv
import os

app = Flask(__name__)

# --- RUTA UNIFICADA PARA /review/add ---
@app.route('/review/add', methods=['POST', 'GET'])
def manage_reviews():
    archivo = 'cloths.csv'
    
    # 1. Lógica GET: Solo para verificar existencia (Query Params)
    if request.method == 'GET':
        cust_id_buscado = request.args.get('cust_id')
        
        if not cust_id_buscado:
            return jsonify({"error": "Falta el parámetro cust_id"}), 400

        encontrado = False
        if os.path.exists(archivo):
            with open(archivo, mode='r', encoding='utf-8') as f:
                # Usamos DictReader para identificar columnas por nombre
                reader = csv.DictReader(f)
                for row in reader:
                    if row['cust_id'] == cust_id_buscado:
                        encontrado = True
                        break
        
        if encontrado:
            return jsonify({"exists": True, "message": f"El cliente {cust_id_buscado} existe."}), 200
        else:
            return jsonify({"exists": False, "message": "Cliente no encontrado."}), 404

    # 2. Lógica POST: Solo para guardar datos nuevos (Form-data)
    if request.method == 'POST':
        try:
            # Extraemos del Body para evitar filas incompletas en el CSV
            cust_id = request.form.get('cust_id')
            product_id = request.form.get('productId')
            rating = request.form.get('Rating')
            product = request.form.get('product')
            p_type = request.form.get('product_type')

            # Validamos que no se guarden datos vacíos
            if not all([cust_id, product_id, rating, product, p_type]):
                return jsonify({"error": "POST rechazado: Faltan datos para completar la fila"}), 400

            with open(archivo, mode='a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([cust_id, product_id, rating, product, p_type])

            return jsonify({"status": "success", "message": "¡Guardado exitosamente!"}), 201

        except Exception as e:
            return jsonify({"error": str(e)}), 500

# --- RUTA PARA VER TODO (Opcional) ---
@app.route('/review/view', methods=['GET'])
def view_reviews():
    # ... (Tu código actual de view_reviews está perfecto aquí) ...
    return jsonify({"info": "Ruta de lectura activa"}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)