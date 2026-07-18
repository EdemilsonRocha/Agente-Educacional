from agno.agent import Agent
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv

load_dotenv()

agente = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    description="você é um homem", 
    markdown=True
)

while True:

    pergunta=input("digite uma mensagem: ")

    if pergunta == "sair":
        print("encerrando agente")
        break
    else:
        agente.print_response(pergunta)








