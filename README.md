# Desafio b2bflow — Envio de mensagens via WhatsApp

Script em Python que lê contatos cadastrados no Supabase e envia, para cada um, uma mensagem personalizada no WhatsApp usando a Z-API.

Mensagem enviada: `Olá, {nome} tudo bem com você?`

## Tecnologias

- Python
- Supabase (banco de dados dos contatos)
- Z-API (envio das mensagens no WhatsApp)

## Como configurar

### 1. Instalar as dependências

    pip install -r requirements.txt

### 2. Criar a tabela no Supabase

No SQL Editor do Supabase, rode:

    create table contatos (
        id bigint generated always as identity primary key,
        nome text not null,
        telefone text not null
    );

    insert into contatos (nome, telefone) values
        ('Maria', '5531999999999'),
        ('João', '5531988888888'),
        ('Ana', '5531977777777');

O telefone deve estar no formato: 55 + DDD + número (ex: 5531999999999).

### 3. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto (use o `.env.example` como modelo) e preencha com suas credenciais:

    SUPABASE_URL=sua_url_do_supabase
    SUPABASE_KEY=sua_chave_do_supabase
    ZAPI_ID=id_da_sua_instancia
    ZAPI_TOKEN=token_da_sua_instancia
    ZAPI_CLIENT_TOKEN=token_de_seguranca_da_conta

## Como rodar

    python main.py

As mensagens serão enviadas para os contatos cadastrados (no máximo 3).

## Observação

O cabeçalho "MENSAGEM DE TESTE" que aparece nas mensagens é adicionado automaticamente pela Z-API por se tratar de uma conta gratuita (trial). Não faz parte do código — a mensagem enviada pela aplicação é exatamente `Olá, {nome} tudo bem com você?`.