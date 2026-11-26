from flask import Blueprint, request, jsonify, session

from schemas.chat_dto import ChatRequest, ChatResponse
from service.chat_service import ChatService

chat_bp = Blueprint('chat', __name__)

chat_service = ChatService(arquivos_caminho="/dados/")

@chat_bp.route('/chat', methods=['POST'])
def chat():
    try:
        # Recebe a mensagem do JSON enviado pelo React
        try:
            chat_request = ChatRequest.from_dict(request.json)
        except ValueError as e:
            return jsonify({'resposta': str(e)}), 400
        # Obter o modo de chat atual da sessão
        modo_chat = session.get('chat_mode', 'standard')

        resposta_melora, modo_chat_atual = chat_service.processar_mensagem(mensagem=chat_request.message, chat_mode=modo_chat)

        # Atualizar o modo de chat e salva para a próxima intereção
        session['chat_mode'] = modo_chat_atual
        
        # Cria a resposta usando o DTO
        chat_response = ChatResponse(response=resposta_melora, chat_mode=modo_chat_atual)
        
        return jsonify(chat_response.to_dict())
    except Exception as error:
        print(f"Erro na requisição: {error}")
        return jsonify({'resposta': 'Ocorreu um erro no servidor. Tente novamente mais tarde.'})

