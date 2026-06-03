from agno.agent import Agent
from agno.models.google import Gemini
from pypdf import PdfReader
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
import os

load_dotenv()

# TESTE API KEY
google_key = os.getenv("GOOGLE_API_KEY")

if not google_key:
    raise ValueError("GOOGLE_API_KEY não encontrada")

print("API carregada!")

# Caminho PDF
arquivo = "./data/Bio.pdf"

# Verifica se existe
if not os.path.exists(arquivo):
    raise FileNotFoundError(
        "Bio.pdf não encontrado dentro da pasta data"
    )

# Verifica se está vazio
if os.path.getsize(arquivo) == 0:
    raise ValueError(
        "Bio.pdf está vazio"
    )

# Abrir PDF
try:
    reader = PdfReader(arquivo)

except Exception as e:
    raise ValueError(
        f"Erro ao abrir PDF: {e}"
    )

# Extrair texto
texto = ""

for page in reader.pages:

    conteudo = page.extract_text()

    if conteudo:
        texto += conteudo

# Verifica extração
if texto.strip() == "":
    raise ValueError(
        "Não foi possível extrair texto do PDF."
    )

# Criando agente
agent_bio = Agent(

    model=Gemini(
        id="gemini-2.5-flash"
    ),

    instructions=f"""
Use o texto abaixo para responder perguntas:

{texto}
""",

    markdown=True
)

# API
app = FastAPI()

class Pergunta(BaseModel):
    pergunta: str

@app.post("/chat")
def chat(data: Pergunta):

    resposta = agent_bio.run(
        data.pergunta
    )

    return {
        "pergunta": data.pergunta,
        
        "resposta": resposta.content
    }