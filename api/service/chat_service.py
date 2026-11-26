from flask import session

from melora.interpretador import interpretar

class ChatService:
    def __init__(self, arquivos_caminho: str):
        self.arquivos = arquivos_caminho

    def processar_mensagem(self, mensagem, chat_mode) -> str:
        """
        Processa a mensagem recebida e retorna a resposta do chatbot.
        Args:
            payload (dict): O payload contendo a mensagem e outros dados.
        Returns:
            str: A resposta do chatbot.
        """
        return interpretar(mensagem, self.usuario, chat_mode, self.arquivos)