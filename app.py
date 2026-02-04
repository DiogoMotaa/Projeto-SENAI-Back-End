from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# Configuração da conexão com o MySQL
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          
        password="dioguinho1234", 
        database="EcoWave"    
    )

# ROTA 1: Cadastrar Usuário
@app.route('/usuarios', methods=['POST'])
def cadastrar_usuario():
    dados = request.json
    
    # Se receber uma lista [], cadastra todos os usuários da lista
    if isinstance(dados, list):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            for item in dados:
                cursor.execute("INSERT INTO usuario (nome, email) VALUES (%s, %s)", 
                               (item.get('nome'), item.get('email')))
            conn.commit()
            cursor.close()
            conn.close()
          
            return jsonify({"mensagem": f"{len(dados)} usuários cadastrados!"}), 201
        except Exception as e:
            return jsonify({"erro": str(e)}), 500

    # Se receber apenas um {}, faz o cadastro normal
    nome = dados.get('nome')
    email = dados.get('email')
    
    if not nome or not email:
        return jsonify({"erro": "Nome e email são obrigatórios"}), 400
        
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuario (nome, email) VALUES (%s, %s)", (nome, email))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"mensagem": f"Usuário {nome} criado com sucesso!"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500


# NOVA ROTA: Cadastrar Localização (Praia)
@app.route('/locais', methods=['POST'])
def cadastrar_local():
    dados = request.json
    nome = dados.get('nome_praia')
    dificuldade = dados.get('dificuldade') # Multiplicador de XP
    
    if not nome or not dificuldade:
        return jsonify({"erro": "Nome da praia e dificuldade são obrigatórios"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO localizacao (nome_praia, dificuldade) VALUES (%s, %s)", (nome, dificuldade))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"mensagem": f"Local {nome} cadastrado com sucesso!"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

# ROTA 2: Registrar Coleta e Calcular XP (Gamificação)
@app.route('/coletas', methods=['POST'])
def registrar_coleta():
    dados = request.json
    u_id = dados.get('id_usuario')
    l_id = dados.get('id_local')
    peso = dados.get('peso_lixo')
    tipo = dados.get('tipo_lixo')

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Busca a dificuldade do local para o cálculo de XP
        cursor.execute("SELECT dificuldade FROM localizacao WHERE id = %s", (l_id,))
        local = cursor.fetchone()
        
        if not local:
            return jsonify({"erro": "Localização não encontrada"}), 404

        # Cálculo de XP: peso * dificuldade * 10
        xp_ganho = int(peso * local['dificuldade'] * 10)

        # 1. Insere o registro da coleta
        cursor.execute("""
            INSERT INTO registrocoleta (id_usuario, id_local, peso_lixo, tipo_lixo, xp_ganho) 
            VALUES (%s, %s, %s, %s, %s)
        """, (u_id, l_id, peso, tipo, xp_ganho))
        
        # 2. Atualiza o XP total do usuário
        cursor.execute("UPDATE usuario SET xp_total = xp_total + %s WHERE id = %s", (xp_ganho, u_id))
        
        # --- INICIO DA NOVA LÓGICA DE NÍVEL --- ( a cada 500 xp altera o nível)
        # 3. Busca o novo XP total para calcular o nível
        cursor.execute("SELECT xp_total FROM usuario WHERE id = %s", (u_id,))
        usuario_info = cursor.fetchone()
        novo_xp = usuario_info['xp_total']
        
        # Calcula o nível (Ex: sobe 1 nível a cada 500 XP)
        # 0-499 XP = Nível 1 | 500-999 XP = Nível 2 | 1000+ XP = Nível 3
        novo_nivel = (novo_xp // 500) + 1
        
        # 4. Atualiza o nível no banco de dados
        cursor.execute("UPDATE usuario SET nivel = %s WHERE id = %s", (novo_nivel, u_id))
        # --- FIM DA NOVA LÓGICA DE NÍVEL ---

        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            "mensagem": "Coleta registrada!", 
            "xp_ganho": xp_ganho,
            "novo_xp_total": novo_xp,
            "nivel_atual": novo_nivel
        }), 201

    except Exception as e:
        return jsonify({"erro": str(e)}), 500

# ROTA 3: Ranking
@app.route('/ranking', methods=['GET'])
def ver_ranking():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT nome, xp_total, nivel FROM usuario ORDER BY xp_total DESC")
        ranking = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(ranking), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)