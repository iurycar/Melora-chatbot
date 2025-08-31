from flask import Flask, request, jsonify, session
from flask_cors import CORS
from dotenv import load_dotenv
import os
from interpretador import interpretar

# Carrega as variáveis de ambiente do arquivo .env
# Questão de segurança para não manter as chave das APIs abertas
load_dotenv()

# Inicializa o FLask
app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY")
# Habilita o CORS com suporte a credenciais (cookies) para permitir requesições do REACT
CORS(app, supports_credentials=True)   

# Rota da API para o chatbot
@app.route('/chat', methods=['POST'])
def chat():
    try:
        # Recebe a mensagem do JSON enviado pelo React
        data = request.json

        if not data or 'mensagem' not in data:
            return jsonify({'resposta': 'Por favor, forneça uma mensagem na requisição'})

        mensagem = data.get('mensagem', '')
        usuario = data.get('usuario', 'Convidado')

        # Obter o modo de chat atual da sessão
        modo_chat = session.get('chat_mode', 'standard')

        # Envia a mensagem e o modo do chat para o interpretador
        resposta_chatbot, modo_chat_atual = interpretar(mensagem, usuario, modo_chat)

        # Atualizar o modo de chat e salva para a próxima intereção
        session['chat_mode'] = modo_chat_atual

        return jsonify({'resposta': resposta_chatbot, 'modo_chat': modo_chat_atual})

    except Exception as error:
        print(f"Erro na requisição: {error}")
        return jsonify({'resposta': 'Ocorreu um erro no servidor. Tente novamente mais tarde.'})
    
    # Configurar a resposta em formato json para devolver para o site
    #dados = {'user':'Iury', 'resposta':'resposta_construida', 'demanda':'realizar_tal_tarefa'}

if __name__ == "__main__":
    app.run(debug=True)
    
    '''print("🌸 Chatbot iniciado.")
    while True:
        mensagem = str(input("Você: "))
        usuario = "Iury"
        arquivos = "/dados/"
        interpretado = interpretar(mensagem, usuario, arquivos)
        print(interpretado)'''
