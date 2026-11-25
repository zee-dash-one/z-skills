# Catálogo por tarefa — skills e fluxos

Escolha pela **tarefa**, não pela pasta. Este índice é a forma legível e linkada de decidir o que usar: cada nome abre o arquivo canônico. A tabela do [`README.md`](README.md) continua sendo o inventário por categoria; aqui o critério é "o que o usuário pediu".

## Como escolher

1. Achou a tarefa abaixo? Abra o **fluxo** primeiro — ele já vem com a ordem dos passos e as skills de cada um. Se não houver fluxo, comece pela skill cuja descrição bate com o pedido. Em agente sem acesso a este arquivo, a skill [`escolher-skills`](operacao/escolher-skills/SKILL.md) traz o mesmo mapa em versão curta.
2. A `description` no frontmatter decide a chamada; o `SKILL.md` é a instrução. Não decore o catálogo de memória: abra o link.
3. Texto para rede social termina em [`humanizar-posts-ptbr`](conteudo/escrita/humanizar-posts-ptbr/SKILL.md). Notícia termina em [`qualidade-noticias`](conteudo/escrita/qualidade-noticias/SKILL.md) e depois passa por revisão humana.
4. Cérebro sem terminal não usa skill que manda rodar comando (a lista `NEEDS_TERMINAL` do script de instalação). Nunca escreva senha, chave ou dado pessoal em skill ou fluxo — use [`senhas-no-cofre`](operacao/senhas-no-cofre/SKILL.md).
5. Se a skill citada no fluxo não estiver disponível no agente, siga o bom senso e avise o usuário.

"Quem costuma usar" é sugestão de routing, não regra: cada agente escolhe conforme a tarefa e o que tem habilitado.

## A. Texto: post, artigo, e-mail

| Tarefa | Skills | Fluxo | Quem costuma usar |
|---|---|---|---|
| Post ou legenda para LinkedIn/Instagram | [abertura-forte](conteudo/escrita/abertura-forte/SKILL.md), [humanizar-posts-ptbr](conteudo/escrita/humanizar-posts-ptbr/SKILL.md), [writer-groq-routing](conteudo/escrita/writer-groq-routing/SKILL.md) | [Escrever post para redes sociais](fluxos/post-redes-sociais.md) | Writer, Redes sociais |
| Artigo longo (Medium, LinkedIn Artigos, blog) | [artigo-longo-narrativo](conteudo/escrita/artigo-longo-narrativo/SKILL.md), [narrative-architect](conteudo/escrita/narrative-architect/SKILL.md), [sliding-narrative](conteudo/escrita/sliding-narrative/SKILL.md), [abertura-forte](conteudo/escrita/abertura-forte/SKILL.md), [humanizar-posts-ptbr](conteudo/escrita/humanizar-posts-ptbr/SKILL.md) | — | Writer |
| Juntar notas fragmentadas em texto contínuo | [narrative-fusion](conteudo/escrita/narrative-fusion/SKILL.md) | — | Writer, Gandalf |
| Prosa técnica com lastro doméstico | [pait](conteudo/escrita/pait/SKILL.md), [dialectical-vector](conteudo/escrita/dialectical-vector/SKILL.md) | — | Writer |
| Voz literária com ironia e gravidade | [stylistic-fusion](conteudo/escrita/stylistic-fusion/SKILL.md) | — | Writer (uso pontual) |
| E-mail profissional ou mensagem formal | [meus-arquivos](operacao/meus-arquivos/SKILL.md) | [Escrever e-mail profissional](fluxos/email-profissional.md) | Email, Writer |
| Escrever prompt para outro LLM/agente | [prompt-builder](conteudo/escrita/prompt-builder/SKILL.md) | — | Gandalf, PM |
| Gerar rascunho em provedor gratuito | [writer-groq-routing](conteudo/escrita/writer-groq-routing/SKILL.md) | — | Writer |
| Resumir texto colado, tirar tópicos ou lista de tarefas | [meus-arquivos](operacao/meus-arquivos/SKILL.md) | [Resumir e organizar um texto](fluxos/resumir-e-organizar-texto.md) | qualquer bot |

## B. Notícia checada (Reserva em Dia)

O caminho completo está no [Guia: notícia curta com nota 9,8](conteudo/escrita/GUIA-NOTICIAS.md).

| Tarefa | Skills | Fluxo | Quem costuma usar |
|---|---|---|---|
| Resumir notícia, manchete ou card | [pesquisa-na-web](operacao/pesquisa-na-web/SKILL.md), [resumo-noticias](conteudo/escrita/resumo-noticias/SKILL.md), [narrative-fusion](conteudo/escrita/narrative-fusion/SKILL.md), [humanizar-posts-ptbr](conteudo/escrita/humanizar-posts-ptbr/SKILL.md) | [Resumir notícia com fonte e data](fluxos/resumir-noticia.md) | Writer, Tendências |
| Explicar o que um dado não quer dizer | [desmistificacao-noticias](conteudo/escrita/desmistificacao-noticias/SKILL.md), [dialectical-vector](conteudo/escrita/dialectical-vector/SKILL.md), [pait](conteudo/escrita/pait/SKILL.md), [humanizar-posts-ptbr](conteudo/escrita/humanizar-posts-ptbr/SKILL.md) | [Escrever a desmistificação de uma notícia](fluxos/escrever-desmistificacao.md) | Writer |
| Definir ações práticas / "O que fazer" | [criar-fluxo](operacao/criar-fluxo/SKILL.md), [plan-and-breakdown](engenharia/plan-and-breakdown/SKILL.md), [tecnicas-acoes-noticias](conteudo/escrita/tecnicas-acoes-noticias/SKILL.md), [pait](conteudo/escrita/pait/SKILL.md), [humanizar-posts-ptbr](conteudo/escrita/humanizar-posts-ptbr/SKILL.md) | [Definir o que fazer na notícia](fluxos/definir-acoes-da-noticia.md) | Writer, Marketing |
| Dar nota por notícia antes de publicar | [qualidade-noticias](conteudo/escrita/qualidade-noticias/SKILL.md) (traz o avaliador) | [Avaliar notícias antes de publicar](fluxos/avaliar-noticias-antes-de-publicar.md) | Writer, POs |
| Verificar fato que muda (clima, preço, órgão) | [pesquisa-na-web](operacao/pesquisa-na-web/SKILL.md) | — | Tendências, Writer |

## C. Pesquisa e idioma

| Tarefa | Skills | Fluxo | Quem costuma usar |
|---|---|---|---|
| Pesquisar na internet e ler página pública | [pesquisa-na-web](operacao/pesquisa-na-web/SKILL.md) | — | Tendências, Writer, Gandalf |
| Localizar pt-BR → inglês americano | [localizar-ptbr-en](conteudo/localizacao/localizar-ptbr-en/SKILL.md) e, obrigatoriamente depois, [reforco-localizacao-en](conteudo/localizacao/reforco-localizacao-en/SKILL.md) | — | Writer |

## D. Imagem

| Tarefa | Skills | Fluxo | Quem costuma usar |
|---|---|---|---|
| Deixar contas de imagem prontas e logadas | [senhas-no-cofre](operacao/senhas-no-cofre/SKILL.md), [leonardo-ai](midia/imagem/leonardo-ai/SKILL.md), [tensorart](midia/imagem/tensorart/SKILL.md) | [Preparar as contas de imagem](fluxos/preparar-contas-de-imagem.md) | Image |
| Pedido de imagem, logo, arte ou ilustração | [image-visual-routing](midia/imagem/image-visual-routing/SKILL.md), [image-style-presets](midia/imagem/image-style-presets/SKILL.md) | [Gerar imagens](fluxos/gerar-imagens.md) | Image |
| Prompt e estilo no Leonardo.ai | [leonardo-ai-prompts](midia/imagem/leonardo-ai-prompts/SKILL.md), [leonardo-ai](midia/imagem/leonardo-ai/SKILL.md) | [Gerar imagens](fluxos/gerar-imagens.md) | Image |
| Upscale, remover fundo, Canvas, tokens | [leonardo-ai-edicao-e-tokens](midia/imagem/leonardo-ai-edicao-e-tokens/SKILL.md) | — | Image |
| Gerar sprites de jogo | [image-visual-routing](midia/imagem/image-visual-routing/SKILL.md) (rota própria) | — | Image |

## E. Áudio e vídeo

| Tarefa | Skills | Fluxo | Quem costuma usar |
|---|---|---|---|
| Narração curta (≤3 min) | [audio-elevenlabs-tts](midia/audio/audio-elevenlabs-tts/SKILL.md) | — | Áudio |
| Jingle ou música curta | [suno-music-jingle](midia/audio/suno-music-jingle/SKILL.md) | — | Áudio |
| Short 9:16 (YouTube/Instagram) | [video-shorts-routing](midia/video/video-shorts-routing/SKILL.md), [pixverse-video](midia/video/pixverse-video/SKILL.md), [google-ai-studio-veo](midia/video/google-ai-studio-veo/SKILL.md) | — | Video |
| Vídeo de IA fora de Shorts | [video-shorts-routing](midia/video/video-shorts-routing/SKILL.md) para escolher a rota | — | Video |

## F. Projeto, código e agentes de código

| Tarefa | Skills | Quem costuma usar |
|---|---|---|
| Organizar projeto local para Cursor/agente | [estrutura-projeto-agentes](engenharia/estrutura-projeto-agentes/SKILL.md) | Gandalf |
| Mostrar ou executar comandos no PC do usuário | [instrucoes-para-cursor-local](engenharia/instrucoes-para-cursor-local/SKILL.md) | Gandalf |
| Transformar ideia em spec + tarefas testáveis | [plan-and-breakdown](engenharia/plan-and-breakdown/SKILL.md) | Gandalf, POs |
| Abrir, auditar ou mesclar PR | [pr-flow](engenharia/pr-flow/SKILL.md) | Gandalf |
| Verificar entrega / escrever smoke test | [smoke-test-entrega](engenharia/smoke-test-entrega/SKILL.md) | Gandalf, POs |

## G. Operação do dia a dia

| Tarefa | Skills | Fluxo | Quem costuma usar |
|---|---|---|---|
| Ver ou criar compromisso; buscar e ler e-mail | [google-agenda-e-email](operacao/google-agenda-e-email/SKILL.md) | [Ver e organizar minha agenda](fluxos/google-agenda.md), [Ler e resumir meus e-mails](fluxos/gmail.md) | Email, WhatsApp |
| Guardar, ler ou enviar arquivo | [meus-arquivos](operacao/meus-arquivos/SKILL.md) | — | qualquer bot |
| Entrar em site com login/2FA sem ver a senha | [senhas-no-cofre](operacao/senhas-no-cofre/SKILL.md) | [Entrar numa conta Google](fluxos/entrar-no-google.md) | bots com Computador |
| Criar, mudar ou apagar fluxo de trabalho | [criar-fluxo](operacao/criar-fluxo/SKILL.md) | — | Gandalf, Malfoyd |
| Criar/atualizar tarefa repetitiva (cron) | [opencode-cron-tarefas](operacao/opencode-cron-tarefas/SKILL.md) | — | Gandalf |
| Avisar o Hil ou registrar cron executado | [opencode-notificacoes](operacao/opencode-notificacoes/SKILL.md) | — | Gandalf |
| Ler ou manter a bio da pessoa no app | [perfil-da-pessoa](operacao/perfil-da-pessoa/SKILL.md) | — | Six, Malfoyd |

## H. Coordenação entre bots

| Tarefa | Skills | Quem costuma usar |
|---|---|---|
| Pedido do Hil que outro bot vai executar; regra/tarefa nova em projeto | [ponte-humana](operacao/ponte-humana/SKILL.md) | Malfoyd |
| Decidir quais skills e fluxos usar diante de uma tarefa com várias etapas | [escolher-skills](operacao/escolher-skills/SKILL.md) | qualquer agente (primeiro passo) |

## I. Produto Devotio

| Tarefa | Skills | Quem costuma usar |
|---|---|---|
| Decidir funcionalidade, permissão ou papel | [devotio-decisao-reformada](projetos/devotio/devotio-decisao-reformada/SKILL.md) | PO Devotio |
| Comunicar mudança sem soar como changelog | [devotio-valores-nao-changelog](projetos/devotio/devotio-valores-nao-changelog/SKILL.md) | Marketing, PO Devotio |

## Ao adicionar skill ou fluxo

1. Escreva o `SKILL.md` ou o `.md` do fluxo curto, com `description` / `titulo` que digam quando usar.
2. Atualize a tabela do [`README.md`](README.md) **e** a linha correspondente neste catálogo — no mesmo dia.
3. Rode `python3 tests/validar_fluxos.py` (confere título, quando, passos e skills citadas) e um checador de links relativos:
   `python3 - <<'PY'` com regex de `[...](...)` e `Path(link).exists()` para todo link `.md`.
