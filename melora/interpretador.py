import random
from melora.organizador import organizar, chat_avancado
from melora.treinar import termos_chaves, respostas_termos

def interpretar(mensagem, usuario, modo_chat, arquivos_caminho="/dados/"):
    
    # Modo avançado do chat, envia a mensagem para ser trata pelo Gemini
    if modo_chat == 'avancado':
        if mensagem.lower() == 'sair':
            return "Ok, desativando o modo avançado. Como posso te ajudar com as tarefas normais?", "standard"

        resposta_gemini = chat_avancado(mensagem)
        return resposta_gemini, "avancado"

    # Modo padrão (standard) do chat
    chaves = termos_chaves()
    respostas = respostas_termos()

    mensagem = mensagem.lower() # Deixa a mensagem em minúsculo.
    msg_chave = set() # Cria um conjunto, para evitar duplicidade

    # O(n^2)
    # Busca as palavras chaves armazenadas no dict termos e compara com as palavras contidas na mensagem
    for frase_chave, termo_associado in chaves.items():
        if frase_chave in mensagem:
            msg_chave.add(termo_associado) # Adiciona as palavras chaves da mensagem
    
    if not msg_chave:
        return "Desculpe, não entendi. Você pode tentar reformular sua pergunta ou pedir 'ajuda'.", 'standard'
    
    resposta = construir_frase(list(msg_chave), usuario, respostas)
    
    # Se o chat avançado foi solicitado, muda o modo para a próxima interação
    if 'chat_avancado' in msg_chave:
        return resposta, 'avancado'

    return resposta, 'standard'


def construir_frase(chaves, usuario, respostas):
    trechos_resposta = [] # Armazena os trechos da resposta que foi construída
    prefixo = " " # Adicionado no começo das resposta da Liora
    
    for chave in chaves:
        processo = respostas[chave]

        if isinstance(processo, int):
            trecho = organizar(processo, usuario)
            trechos_resposta.append(trecho)
        elif isinstance(processo, str):
            trechos_resposta.append(processo)
 
    return prefixo + ".\n".join(trechos_resposta)


if __name__ == "__main__":
    print("\n🌸 Chatbot iniciado.")
    while True:
        mensagem = str(input("Você: "))
        usuario = "Iury"
        interpretado = interpretar(mensagem, usuario)
        print(interpretado)
