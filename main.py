import os
import logging
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

# Configuração de logs
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")


def get_contatos(supabase: Client, limit: int = 3) -> list[dict]:
    """Busca até `limit` contatos ativos no Supabase."""
    response = (
        supabase.table("contatos")
        .select("nome, telefone")
        .eq("ativo", True)
        .limit(limit)
        .execute()
    )
    return response.data


def send_whatsapp(phone: str, message: str) -> bool:
    """Envia mensagem via Z-API. Retorna True se bem-sucedido."""
    url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"

    headers = {"Content-Type": "application/json"}
    if ZAPI_CLIENT_TOKEN:
        headers["Client-Token"] = ZAPI_CLIENT_TOKEN

    payload = {
        "phone": phone,
        "message": message,
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()
        logger.info(f"Mensagem enviada para {phone} ✅")
        return True
    except requests.exceptions.HTTPError as e:
        logger.error(f"Erro HTTP ao enviar para {phone}: {e} — {response.text}")
    except requests.exceptions.ConnectionError:
        logger.error(f"Erro de conexão ao enviar para {phone}")
    except requests.exceptions.Timeout:
        logger.error(f"Timeout ao enviar para {phone}")

    return False


def main():
    # Validação das variáveis de ambiente obrigatórias
    required_vars = ["SUPABASE_URL", "SUPABASE_KEY", "ZAPI_INSTANCE_ID", "ZAPI_TOKEN"]
    missing = [v for v in required_vars if not os.getenv(v)]
    if missing:
        logger.error(f"Variáveis de ambiente ausentes: {', '.join(missing)}")
        raise SystemExit(1)

    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

    logger.info("Buscando contatos no Supabase")
    contatos = get_contatos(supabase, limit=3)

    if not contatos:
        logger.warning("Nenhum contato ativo encontrado no banco.")
        return

    logger.info(f"{len(contatos)} contato(s) encontrado(s). Iniciando envios.")

    sucesso = 0
    falha = 0

    for contato in contatos:
        nome = contato["nome"]
        telefone = contato["telefone"]
        mensagem = f"Olá, {nome} tudo bem com você?"

        logger.info(f"Enviando para {nome} ({telefone})")
        if send_whatsapp(telefone, mensagem):
            sucesso += 1
        else:
            falha += 1

    logger.info(f"Concluído. ✅ {sucesso} enviado(s) | ❌ {falha} falha(s)")


if __name__ == "__main__":
    main()