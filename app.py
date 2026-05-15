from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Dados em memória
PRODUTOS = [
    {"id": 1, "nome": "Camisa Básica",   "preco":  49.90, "categoria": "vestuario"},
    {"id": 2, "nome": "Calça Jeans",       "preco": 159.90, "categoria": "vestuario"},
    {"id": 3, "nome": "Tênis Esportivo",   "preco": 299.00, "categoria": "calcados"},
    {"id": 4, "nome": "Notebook",          "preco": 3499.00,"categoria": "eletronicos"},
    {"id": 5, "nome": "Fone Bluetooth",    "preco": 199.00, "categoria": "eletronicos"},
]

USUARIOS = {
    1: {"id": 1, "nome": "Ana",   "email": "ana@exemplo.com"},
    2: {"id": 2, "nome": "Bruno", "email": "bruno@exemplo.com"},
}

# --- FUNÇÃO DE VALIDAÇÃO (Necessária para a Parte 2 - Teste de JSON Inválido) ---
def validate_json():
    raw = request.get_data(as_text=True)
    if not raw:
        return None, (jsonify({"error": "O corpo da requisição está vazio. Esperava-se um JSON."}), 400)
    try:
        return json.loads(raw), None
    except json.JSONDecodeError as e:
        return None, (jsonify({
            "error": f"JSON Inválido: {e.msg} na linha {e.lineno} coluna {e.colno}"
        }), 400)

# --- PARTE 1: CALCULADORA (Usando GET e Parâmetros de URL) ---
@app.get("/calculadora/dividir")
def divide():
    a_raw = request.args.get("a")
    b_raw = request.args.get("b")
    if a_raw is None or b_raw is None:
        return jsonify({"error": "Os parâmetros 'a' e 'b' são obrigatórios na URL"}), 400
    try:
        a, b = float(a_raw), float(b_raw)
    except ValueError:
        return jsonify({"error": "Os parâmetros 'a' e 'b' devem ser números"}), 400
    if b == 0:
        return jsonify({"error": "Divisão por zero não é permitida"}), 400
    return jsonify({"operation": "dividir", "result": a / b}), 200

@app.get("/calculadora/multiplicar")
def multiply():
    a_raw = request.args.get("a")
    b_raw = request.args.get("b")
    if a_raw is None or b_raw is None:
        return jsonify({"error": "Os parâmetros 'a' e 'b' são obrigatórios na URL"}), 400
    try:
        a, b = float(a_raw), float(b_raw)
    except ValueError:
        return jsonify({"error": "Os parâmetros 'a' e 'b' devem ser números"}), 400
    return jsonify({"operation": "multiplicar", "result": a * b}), 200

# PARTE 2: teste exploratório
@app.post("/usuarios")
def criar_usuario():
    data, err = validate_json() 
    if err: return err # se o json estiver errado, retorna erro
    
    nome = data.get("nome")
    email = data.get("email")
    if not nome or not email:
        return jsonify({"error": "Campos 'nome' e 'email' são obrigatórios"}), 400
    
    novo_id = max(USUARIOS.keys(), default=0) + 1
    USUARIOS[novo_id] = {"id": novo_id, "nome": nome, "email": email}
    return jsonify(USUARIOS[novo_id]), 201

@app.delete("/usuarios/<int:user_id>")
def deletar_usuario(user_id):
    if user_id not in USUARIOS:
        return jsonify({"error": f"Usuario {user_id} nao encontrado"}), 404
    del USUARIOS[user_id]
    return "", 204

@app.get("/produtos")
def listar_produtos():
    categoria = request.args.get("categoria")
    if categoria:
        return jsonify([p for p in PRODUTOS if p["categoria"] == categoria]), 200
    return jsonify(PRODUTOS), 200

@app.get("/status")
def status():
    return jsonify({"status": "ok", "service": "projeto-teste-api"}), 200

# global error handlers
@app.errorhandler(404)
def not_found(_):
    return jsonify({"error": "Pagina ou recurso nao encontrado"}), 404

@app.errorhandler(405)
def not_allowed(_):
    return jsonify({"error": "Metodo nao permitido para este endpoint"}), 405

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
