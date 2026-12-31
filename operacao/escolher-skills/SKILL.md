---
name: escolher-skills
description: "Use quando uma tarefa pedir várias etapas e precisar decidir quais skills e fluxos de trabalho usar: resumo, notícia, artigo, imagem, áudio, vídeo, pesquisa, arquivos, projeto ou operação. O catálogo completo e linkado fica em z-skills/CATALOGO.md; aqui vai o mapa curto para decidir sem sair da conversa."
version: 1.1.0
author: Z Server
license: MIT
metadata:
  hermes:
    tags: [Skills, Fluxos, Roteamento]
---
# Escolher skills e fluxos

Cada agente decide pelo **tipo de tarefa**, não pelo nome da skill. Se a tarefa tem uma receita pronta, comece pelo fluxo: ele já traz a ordem dos passos e as skills de cada um. Se não tem, escolha pela `description` das skills disponíveis neste agente.

## Mapa curto

| Tarefa | Primeira escolha |
|---|---|
| Post, legenda, e-mail, artigo longo | fluxo Escrever post / Escrever e-mail; skill `artigo-longo-narrativo` |
| Fila do Preparo Urbano | fluxo Fila de notícias do Preparo Urbano. Para retomar, use `reservo`. Para um pedido isolado, abra só `reservo-triagem`, `reservo-corte`, `reservo-triplice`, `reservo-estudos` ou `reservo-entrega`, conforme a etapa. |
| Notícia checada (resumo, desmistificação, ações, nota) | fluxos de notícia; skills `resumo-noticias`, `desmistificacao-noticias`, `tecnicas-acoes-noticias`, `qualidade-noticias` |
| Fato que muda (clima, preço, data, órgão) | `pesquisa-na-web` |
| Texto pt-BR → inglês | `localizar-ptbr-en` e depois `reforco-localizacao-en` |
| Imagem | fluxo Gerar imagens; skills `image-visual-routing`, `image-style-presets`, `leonardo-ai` |
| Narração, jingle, vídeo curto | `audio-elevenlabs-tts`, `suno-music-jingle`, `video-shorts-routing` |
| Projeto, código, PR, entrega | `estrutura-projeto-agentes`, `plan-and-breakdown`, `pr-flow`, `smoke-test-entrega` |
| Falta ferramenta, ou ligar um serviço | `conectar-ferramentas`; depois `servico-github`, `servico-notion`, `servico-supabase` ou `servico-cloudflare` |
| Arquivo, projeto ou comando no PC da pessoa | `acesso-ao-pc` |
| Arquivos, agenda, e-mail, login, cron | `meus-arquivos`, `google-agenda-e-email`, `senhas-no-cofre`, `opencode-cron-tarefas` |
| Pedido do Hil para outro bot | `ponte-humana` |
| Produto Devotio | `devotio-decisao-reformada`, `devotio-valores-nao-changelog` |

## Regras

1. Fluxo primeiro, skill depois: se o fluxo existe, siga os passos dele em ordem e avise em qual passo está.
2. Não invente nome de skill. Se a skill do passo não estiver disponível neste agente, siga o bom senso e diga ao usuário.
3. Todo texto de rede social passa por `humanizacao-textual` no fim. Toda notícia passa por `qualidade-noticias` antes de virar publicação, e ainda depende de revisão humana.
4. Nunca coloque senha, chave ou dado pessoal em skill ou fluxo; use `senhas-no-cofre`.
5. O catálogo completo, com links para todos os arquivos, está em `z-skills/CATALOGO.md` no repositório. Consulte-o quando tiver acesso a ele.
