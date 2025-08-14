# Envio de Mensagens Supabase + Z-API

Script em Python que lê contatos do Supabase e envia mensagens via Z-API.

## Setup

1. Crie a tabela `contatos` no Supabase com:
   - `id` (inteiro, autoincremento)
   - `nome_contato` (texto)
   - `telefone` (texto, formato 5511999991111)
   - `mensagem_enviada` (booleano, default false)
2. Adicione pelo menos 1 contato.

## Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto com:

