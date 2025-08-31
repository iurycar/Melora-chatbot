## Introdução

Este projeto apresenta a **Melora**, um chatbot especializado, desenvolvido para otimizar a gestão de projetos e a organização de cronogramas. Criada para o **Challenge FIAP 2025, em colaboração com a Aché**. 

O objetivo do desafio foi desenvolver uma ferramenta que utilize tecnologias de ponta, como a Inteligência Artificial e o Processamento de Linguagem Natural, para alavancar a eficiência e a colaboração no ambiente corporativo. A Melora é a nossa resposta a essa necessidade, oferecendo uma interface de conversação intuitiva para gerenciar tarefas, monitorar o andamento de projetos e simplificar a comunicação da equipe.

## Como funciona

O funcionamento da **Melora** é baseado em uma arquitetura modular, que divide as responsabilidades em diferentes componentes para garantir escalabilidade e fácil manutenção. A estrutura do chatbot é composta por três módulos principais, além de um sistema de treinamento de dados:

* **`main.py` (API Flask):** Atua como o ponto de entrada da aplicação. Recebe as mensagens do frontend e as direciona para o módulo de interpretação. Gerencia a comunicação entre o cliente e o servidor, garantindo que o estado da conversa (modo padrão ou modo avançado) seja preservado através de sessões.
* **`interpretador.py`:** Funciona como o "cérebro" do chatbot. Processa as mensagens do usuário, identificando palavras-chave e intenções. Decide se a mensagem deve ser tratada por uma lógica interna baseada em regras (modo padrão) ou se deve ser encaminhada para uma **inteligência artificial externa (Google Gemini)** para uma análise mais complexa (modo avançado).
* **`organizador.py`:** É o motor de execução. Se conecta à **API do Google Gemini** para o modo avançado, permitindo que a Melora responda a perguntas complexas de forma mais fluída. Além disso, também lida com a manipulação de arquivos, como o envio e a leitura de cronogramas em formato `.xlsx` ou `.csv` usando a biblioteca `pandas`.
<<<<<<< HEAD
* **`treinar.py`:** Um módulo "separado" para treinamento da Melora. Permite acessar os dados de perguntas e respostas já existentes e adicionar novos dados para aprimorar o conhecimento do chatbot, utilizando os arquivos `termos_chaves.txt` e `respostas.txt`.

Essa arquitetura permite que a Melora ofereça respostas rápidas para comandos simples, enquanto mantém a capacidade de lidar com conversas abertas e complexas, garantindo uma experiência de usuário fluida e poderosa. Além de minimizar custos com o trafégo da API do Gemini.

### Organização dos dados

* **`termos_chaves.txt`:**

**PALAVRA CHAVE // DEMANDA (AÇÃO)**

olá :: cumprimentar

oi :: cumprimentar

minhas tarefas :: minhas_tarefas

minha tarefa :: minhas_tarefas

* **`respostas.txt`:**

**DEMANDA (AÇÃO) || RESPOSTA**

cumprimentar :: Olá, como posso ajudá-lo? 😊

chat_avancado :: 1

minhas_tarefas :: 2

## Pré-requisitos

Para clonar e executar o projeto, você precisará dos seguintes softwares instalados:
* **Python 3.9+:** A linguagem de programação principal do backend.
* **Node.js e npm:** Necessário para rodar o frontend.

Além disso, o projeto utiliza as seguintes bibliotecas Python, que podem ser instaladas via `pip`:

```
bash 
pip install Flask flask-cors python-dotenv pandas openpyxl google-generativeai
```

E um arquivo de configuração para as chaves de API. Crie um arquivo chamado *.env* na raiz do projeto e configure as variáveis de ambiente necessárias para a API do Gemini e a sessão do Flask:

GOOGLE_API_KEY="SUA_CHAVE_AQUI"

FLASK_SECRET_KEY="SUA_CHAVE_SECRETA_ALEATORIA"
