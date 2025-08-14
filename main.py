import os
from supabase import create_client
import requests
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

response = supabase.table("contatos").select("*").limit(3).execute()
contatos = response.data

if not contatos:
    contatos_teste = [
        {"nome_contato": "João Silva", "telefone": "5511999991111", "mensagem_enviada": False},
        {"nome_contato": "Maria Souza", "telefone": "5511988882222", "mensagem_enviada": False},
        {"nome_contato": "Pedro Lima", "telefone": "5511977773333", "mensagem_enviada": False}
    ]
    for c in contatos_teste:
        supabase.table("contatos").insert(c).execute()
    response = supabase.table("contatos").select("*").limit(3).execute()
    contatos = response.data

print("Contatos encontrados:", contatos)

def enviar_mensagem(telefone, mensagem):
    url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/send-text"
    headers = {
        "Authorization": ZAPI_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {"phone": telefone, "message": mensagem}
    print(f"Tentando enviar para {telefone}…")
    response = requests.post(url, json=payload, headers=headers)
    if response.status_code == 200:
        print(f"Mensagem enviada para {telefone}")
        return True
    else:
        print(f"Erro ao enviar para {telefone}: {response.text}")
        return False

for contato in contatos:
    if contato.get("mensagem_enviada"):
        continue
    nome = contato['nome_contato']
    telefone = contato['telefone']
    mensagem = f"Olá {nome}, tudo bem com você?"
    sucesso = enviar_mensagem(telefone, mensagem)
    if sucesso:
        supabase.table("contatos").update({"mensagem_enviada": True}).eq("id", contato["id"]).execute()
