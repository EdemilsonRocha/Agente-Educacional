# Agente de IA com Agno e OpenAI

## Descrição

Este projeto demonstra a criação de um agente de Inteligência Artificial utilizando a biblioteca **Agno** integrada aos modelos da **OpenAI**.

O programa inicia um chat interativo no terminal, permitindo que o usuário envie perguntas para o agente até que seja digitado `sair`.

## Tecnologias Utilizadas

* Python 3.10+
* Agno
* OpenAI API
* python-dotenv

## Estrutura do Projeto

```text
.
├── main.py
├── .env
├── requirements.txt
└── README.md
```

## Instalação

1. Clone este repositório:

```bash
git clone <url-do-repositorio>
```

2. Acesse a pasta do projeto:

```bash
cd nome-do-projeto
```

3. Crie um ambiente virtual (opcional, mas recomendado):

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

4. Instale as dependências:

```bash
pip install agno openai python-dotenv
```

Ou utilizando um arquivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

## Configuração

Crie um arquivo chamado `.env` na raiz do projeto.

Exemplo:

```env
OPENAI_API_KEY=sua_chave_da_openai
```

Substitua `sua_chave_da_openai` pela sua chave de API.

## Código

O agente é criado utilizando o modelo `gpt-4o-mini`:

```python
agente = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    description="você é um homem",
    markdown=True
)
```

Em seguida, o programa inicia um loop que recebe mensagens do usuário:

```python
while True:
    pergunta = input("digite uma mensagem: ")

    if pergunta == "sair":
        print("encerrando agente")
        break

    agente.print_response(pergunta)
```

## Como Executar

Execute o arquivo principal:

```bash
python main.py
```

Exemplo:

```text
digite uma mensagem: Olá
Olá! Como posso ajudá-lo?

digite uma mensagem: Quem descobriu o Brasil?
O Brasil foi oficialmente descoberto pelos portugueses...

digite uma mensagem: sair
encerrando agente
```

## Funcionalidades

* Chat interativo via terminal.
* Integração com modelos da OpenAI.
* Carregamento automático das variáveis de ambiente.
* Respostas formatadas em Markdown.
* Encerramento do programa com o comando `sair`.

## Dependências

* agno
* openai
* python-dotenv

## Melhorias Futuras

* Manter histórico da conversa.
* Utilizar memória para contexto.
* Adicionar diferentes personalidades ao agente.
* Interface gráfica.
* Interface Web utilizando Streamlit ou Gradio.
* Suporte a múltiplos modelos de IA.

## Licença

Este projeto é disponibilizado para fins de estudo e aprendizado. Sinta-se à vontade para modificá-lo e utilizá-lo em seus próprios projetos.
