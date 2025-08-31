import google.generativeai as genai
from pathlib import Path
import pandas as pd
import os

diretorio = Path(__file__).parent
caminho_arquivos = diretorio / "dados"

# Configurar a API do Gemini
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

# Inicializa o modelo
model = genai.GenerativeModel('gemini-1.5-flash')
chat_session = model.start_chat(history=[])

def organizar(processo, usuario, *args):
    match processo:
        case 1:
            return "Modo avançado da Melora ativado. (Digite 'sair' para desativar esse modo). Por favor, digite sua mensagem." # Ativar o modo avançado
        case 2:
            # O caso 1 parece ser 'pesquisar'. Os parâmetros de 'pesquisar' não estão claros no seu código
            # Se 'pesquisar' precisa de `usuario` e `arquivos`, passe-os.
            # O `*args` pode ser usado para passar termos de busca
            return pesquisar(args)
        case 3:
            # O caso 2 parece ser 'filtrar'
            return filtrar(args)
        case 4:
            # O caso 3 parece ser 'alterar'
            return alterar(args)
        case 5:
            return "Você me digitar 'modo avançado' para tarefas mais complexas."
        case _: # Adicionado para tratar casos não mapeados
            return "Desculpe, não sei como lidar com essa solicitação."

def pesquisar(buscando):
    # Pesquisar em qual arquivo está uma palavra chave
    return f"Pesquisando '{buscando}' no arquivo..."

def filtrar(filtro):
    # Filtrar palavras chaves nas panilhas
    return f"Filtrando '{filtro}' no arquivo..."

def alterar(mudar):
    # Alterar trechos das panilhas
    return f"Alterando o arquivo..."

def chat_avancado(mensagem):
    # Prompt inicial
    prompt_base = "Você é a Melora, uma assistente virtual especializada em cronogramas modulares e gestão de projetos. Responda de forma amigável e útil para a seguinte pergunta:"

    # Envia a mensagem do usuário para o chat do Gemini com o prompt
    resposta = chat_session.send_message(f"{prompt_base}\n{mensagem}")

    return resposta.text