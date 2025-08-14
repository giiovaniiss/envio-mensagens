import os
from supabase import create_client # type: ignore
from dotenv import load_dotenv # type: ignore

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Tenta listar todas as tabelas do banco
try:
    response = supabase.table("contatos").select("*").execute()
    print("Resposta do Supabase:", response.data)
except Exception as e:
    print("Erro ao acessar Supabase:", e)
