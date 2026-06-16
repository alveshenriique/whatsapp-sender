# whatsapp-sender

Script Python que lê contatos cadastrados no Supabase e envia mensagens personalizadas via WhatsApp usando a Z-API.

## Tecnologias

- Python 3
- [Supabase](https://supabase.com) — banco de dados
- [Z-API](https://z-api.io) — envio de mensagens via WhatsApp

## Setup da tabela no Supabase

Crie um projeto no [Supabase](https://supabase.com) e execute o seguinte SQL:

```sql
CREATE TABLE contatos (
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    ativo BOOLEAN DEFAULT TRUE
);

INSERT INTO contatos (nome, telefone) VALUES
('Nome Contato 1', '5511999990001'),
('Nome Contato 2', '5511999990002'),
('Nome Contato 3', '5511999990003');
```

> O telefone deve estar no formato internacional sem `+`: `55` + DDD + número.

## Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com base no `.env.example`:

```env
SUPABASE_URL=https://seu-projeto.supabase.co
SUPABASE_KEY=sua_anon_key
ZAPI_INSTANCE_ID=seu_instance_id
ZAPI_TOKEN=seu_token
ZAPI_CLIENT_TOKEN=seu_client_token  # opcional
```

## Como rodar

```bash
# Criar e ativar ambiente virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Executar
python main.py
```

## Exemplo de saída

```
2026-06-16 18:36:00 [INFO] Buscando contatos no Supabase
2026-06-16 18:36:01 [INFO] 3 contato(s) encontrado(s). Iniciando envios.
2026-06-16 18:36:01 [INFO] Enviando para Nome Contato 1 (5511999990001)
2026-06-16 18:36:01 [INFO] Mensagem enviada para 5511999990001 ✅
2026-06-16 18:36:01 [INFO] Enviando para Nome Contato 2 (5511999990002)
2026-06-16 18:36:01 [INFO] Mensagem enviada para 5511999990002 ✅
2026-06-16 18:36:01 [INFO] Enviando para Nome Contato 3 (5511999990003)
2026-06-16 18:36:01 [INFO] Mensagem enviada para 5511999990003 ✅
2026-06-16 18:36:02 [INFO] Concluído. ✅ 3 enviado(s) | ❌ 0 falha(s)
```