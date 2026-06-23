import os
import logging
import requests
from dotenv import load_dotenv
from supabase import create_client

# Configura o sistema de logs (mostra data/hora e o tipo da mensagem)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)

# 1. Carrega as chaves secretas do arquivo .env
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_ID = os.getenv("ZAPI_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")

# Validação: confere se todas as chaves foram carregadas
chaves = {
    "SUPABASE_URL": SUPABASE_URL,
    "SUPABASE_KEY": SUPABASE_KEY,
    "ZAPI_ID": ZAPI_ID,
    "ZAPI_TOKEN": ZAPI_TOKEN,
    "ZAPI_CLIENT_TOKEN": ZAPI_CLIENT_TOKEN,
}
faltando = [nome for nome, valor in chaves.items() if not valor]
if faltando:
    logging.error("Faltam variáveis no .env: %s", ", ".join(faltando))
    raise SystemExit(1)

# 2. Conecta no Supabase e busca os contatos (no máximo 3)
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
resposta = supabase.table("contatos").select("nome, telefone").limit(3).execute()
contatos = resposta.data

logging.info("Encontrei %d contato(s) no banco.", len(contatos))

# 3. Monta o endereço do Z-API para enviar mensagens
url = f"https://api.z-api.io/instances/{ZAPI_ID}/token/{ZAPI_TOKEN}/send-text"
headers = {
    "Content-Type": "application/json",
    "Client-Token": ZAPI_CLIENT_TOKEN,
}

# 4. Para cada contato, personaliza e envia (com rede de proteção)
enviados = 0
falhas = 0
for contato in contatos:
    nome = contato.get("nome")
    telefone = contato.get("telefone")

    # Pula contato sem nome ou telefone, sem quebrar o programa
    if not nome or not telefone:
        logging.warning("Contato ignorado (faltando nome ou telefone): %s", contato)
        falhas += 1
        continue

    mensagem = f"Olá, {nome} tudo bem com você?"
    corpo = {"phone": telefone, "message": mensagem}

    try:
        envio = requests.post(url, json=corpo, headers=headers, timeout=30)
        envio.raise_for_status()  # se a Z-API responder erro, cai no except
        logging.info("Enviado para %s (%s).", nome, telefone)
        enviados += 1
    except Exception as erro:
        logging.error("Falha ao enviar para %s (%s): %s", nome, telefone, erro)
        falhas += 1

# Resumo final
logging.info("Concluído. Enviados: %d | Falhas: %d", enviados, falhas)