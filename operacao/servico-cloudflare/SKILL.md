---
name: servico-cloudflare
description: "Use para consultar ou mudar a conta Cloudflare do usuario: sites, DNS, Workers e documentacao, pela conexao oficial."
version: 1.0.0
author: Z Server
license: MIT
metadata:
  hermes:
    tags: [Cloudflare, DNS, Workers, MCP, Conexoes]
---
# Cloudflare (ferramenta `mcp_conexoes`, serviço `cloudflare`)

**Quando usar:** ver sites, DNS, Workers e armazenamento da conta, ou mudar algo neles. Dúvida geral sobre a Cloudflare: `docs` já responde.

## Conectar
Ela entra na página da Cloudflare e marca o que libera. Sugira leitura; escrita só para o produto do pedido.

## Como funciona
São poucas ações, e o poder está em uma delas:
- `docs`: documentação. `search`: acha o endpoint certo da API. `whoami`: conta.
- `execute`: roda um pequeno código que chama a API. **Serve para ler e para mudar**, por isso começa em Perguntar. Se ela puser em **Permitido**, vale para tudo o que a conta deixar, até apagar: diga isso se ela perguntar.

## Escolher o alvo
Confirme conta e zona (`GET /zones?name=<domínio>`) antes de qualquer mudança. Mais de uma conta: pergunte.

## Fazer
1. `search` pelo endpoint. 2. `execute` só com `GET`, para ver o estado atual. 3. Mudança num `execute` separado, com uma alteração só, para a prévia do app ser fácil de ler. 4. Leia de novo e conte antes e depois.
- DNS: diga o registro inteiro (tipo, nome, valor, proxy) antes e depois; anote o antigo, que é o caminho de volta.
- Worker: publicar troca o que está no ar; confirme o nome.

## Testar
`whoami` e listar as zonas (`GET /zones`, só nomes).

## Falhas
403: a permissão não foi marcada na entrada; diga qual. `unconfirmed`: leia o estado antes de repetir.

## Quando parar
Registro de e-mail (MX, SPF, DKIM), troca de servidores de nome, apagar zona ou Worker: só com pedido exato. Nunca mostre valor de segredo.

## Ficha
Origem: servidor oficial `mcp.cloudflare.com/mcp`, remoto (nada instalado aqui). Responsável: Cloudflare. Documentação: https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/. Ações e permissões de verdade: `listar` com `servico`, porque o serviço pode mudá-las. Conferido em 24/12/2026: endereço, entrada pela página da Cloudflare e cancelamento ao desconectar; as ações, na documentação, porque nenhuma conta foi usada. Versão em uso e último teste: tela do serviço, em **Recursos → Serviços**.
