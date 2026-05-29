from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.hackernews import HackerNewsTools
from agno.db.sqlite import SqliteDb
from agno.os import AgentOS
from dotenv import load_dotenv
import os

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")

if not groq_key:
    raise ValueError("GROQ_API_KEY não encontrada no arquivo .env")

print("GROQ_API_KEY carregada com sucesso!")

model = Groq(
    id="llama-3.3-70b-versatile",
    api_key=groq_key
)

agent_cto = Agent(
    id="agent_cto",

    db=SqliteDb(
        db_file=".db/memoria.db"
    ),

    add_history_to_context=True,
    num_history_runs=5,
    search_session_history=True,
    num_history_sessions=2,

    description="""
    Você é um especialista em TI com mais de 20 anos de experiência.
    """,

    instructions=[
        "Seja direto ao ponto.",
        "Evite jargão técnico.",
        "Responda de forma didática sem ser superficial.",
        "Sempre use markdown e emojis quando fizer sentido."
    ],

    model=model,
    markdown=True,
    tools=[
        HackerNewsTools()
    ]
)

agent_os = AgentOS(
    agents=[
        agent_cto
    ]
)

app = agent_os.get_app()