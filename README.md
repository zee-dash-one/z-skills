# z-skills

Biblioteca de skills do ecossistema de bots do Hil (Z-ONE). Cada pasta tem um `SKILL.md` com a skill completa.

Esta cópia versionada é a referência. Cada skill usada pelos bots aponta para o arquivo correspondente aqui.

**Para escolher o que usar em uma tarefa, comece pelo [Catálogo por tarefa](CATALOGO.md)**: ele agrupa skills e fluxos com links para os arquivos canônicos. A tabela abaixo é o inventário por categoria. Quem não tem o catálogo à mão usa a skill [`escolher-skills`](operacao/escolher-skills/SKILL.md), com o mapa curto e as regras de decisão.

**Como chegam aos bots.** Para os cérebros do CUBU (o Six, depois o da esposa), `z-server-01/scripts/cubu-chat-bot/cubu-brain-extras.py <container> [--box]` copia as skills, instala os fluxos (`fluxos/`) e **desliga as skills padrão do Hermes que mandam rodar comandos** (lista `NEEDS_TERMINAL`: o cérebro do CUBU não tem terminal; ex.: `google-workspace`). Esse script recusa as MALICEs; as skills do navegador das MALICEs vêm de `z-server-01/scripts/hermes/box-tools/skills/`. **Regras para escrever skills e fluxos:** curtas e só com o que o bot precisa; nomes e textos **sem o prefixo `cubu-`** (o filtro de saída do Thalamus os troca por "[detalhe interno omitido]"); assunto de ferramenta ou site fica só como skill, nunca no `SOUL.md`; nunca coloque senha, chave ou dado pessoal; a descrição (`description`) é o que faz o bot chamar a skill.

## Estrutura

| Categoria | Skill | Para que serve |
|---|---|---|
| `conteudo/escrita` | [abertura-forte](conteudo/escrita/abertura-forte/SKILL.md) | Use ao escrever ou reescrever a abertura (título já dado, 1ª frase, 1º e 2º parágrafos) de artigo longo, ensaio ou post narrativo em pt-B... |
| `conteudo/escrita` | [artigo-longo-narrativo](conteudo/escrita/artigo-longo-narrativo/SKILL.md) | Use ao escrever, revisar ou reescrever artigos longos para LinkedIn Artigos, Medium e blogs, em português brasileiro ou inglês. Produz em... |
| `conteudo/escrita` | [humanizar-posts-ptbr](conteudo/escrita/humanizar-posts-ptbr/SKILL.md) | Etapa final obrigatória antes de entregar qualquer texto de post de LinkedIn ou Instagram (inclusive legendas): marcar traços de escrita ... |
| `conteudo/escrita` | [narrative-architect](conteudo/escrita/narrative-architect/SKILL.md) | Metodologia de engenharia narrativa para orquestração de obras completas (Nível Macro com grafo de nós e arcos de 6-8 partes) e ciclo de produção de capítulos (Nível Micro). |
| `conteudo/escrita` | [sliding-narrative](conteudo/escrita/sliding-narrative/SKILL.md) | Engenharia de prosa contínua com modelo em degradê (A/AB -> B/BC -> C/CD), eliminação de ilhas de pensamento, transições intercapítulos e cura de page-turner. |
| `conteudo/escrita` | [narrative-fusion](conteudo/escrita/narrative-fusion/SKILL.md) | Transforma textos fragmentados em composições fluidas e coesas, reconstruindo a progressão lógica e as transições naturais entre ideias. |
| `conteudo/escrita` | [pait](conteudo/escrita/pait/SKILL.md) | Arquitetura de Prosa e Transformação Integrada (APTI): funde narrativa doméstica com análise técnica densa (Vetor de Concreção vs. Vetor de Lastro). |
| `conteudo/escrita` | [stylistic-fusion](conteudo/escrita/stylistic-fusion/SKILL.md) | Fusão de vozes (60% Wilde / 40% Peterson) para prosa técnica com ironia bucólica e gravidade moral. |
| `conteudo/escrita` | [dialectical-vector](conteudo/escrita/dialectical-vector/SKILL.md) | Função 40/60 de reescrita técnica: refração comportamental (nostalgia) vs. gravidade sistêmica (competência). |
| `conteudo/escrita` | [prompt-builder](conteudo/escrita/prompt-builder/SKILL.md) | Use when writing, refining or testing a prompt or system prompt for another LLM or agent to use (not media generation). |
| `conteudo/escrita` | [writer-groq-routing](conteudo/escrita/writer-groq-routing/SKILL.md) | Use when writing copy, drafts, titles, threads, or transcripts via Groq, OpenRouter free, or SambaNova (Writer operator or any bot follow... |
| `conteudo/escrita` | [resumo-noticias](conteudo/escrita/resumo-noticias/SKILL.md) | Use sempre que for escrever ou revisar resumo de notícia curta (manchete, card, boletim): 3–5 frases com fonte e data, tom calmo e sem número inventado. |
| `conteudo/escrita` | [desmistificacao-noticias](conteudo/escrita/desmistificacao-noticias/SKILL.md) | Use ao escrever o campo "Desmistificação" de notícia com número parcial, suspeita ou recomendação que virou boato; corrige o erro e limita o escopo sem alarme. |
| `conteudo/escrita` | [tecnicas-acoes-noticias](conteudo/escrita/tecnicas-acoes-noticias/SKILL.md) | Use ao escrever "O que fazer" de notícia de serviço: 2–5 passos verificáveis, com canal oficial preservado e sem conselho de saúde ou investimento. |
| `conteudo/escrita` | [qualidade-noticias](conteudo/escrita/qualidade-noticias/SKILL.md) | Use quando o usuário pedir nota por notícia antes de publicar (ex.: 9,8/10); roda a rubrica de 10 critérios com o avaliador incluído e aponta o critério a corrigir. |
| `conteudo/escrita` | [Guia: notícia curta com nota 9,8](conteudo/escrita/GUIA-NOTICIAS.md) | como encadear apuração, resumo, desmistificação, ações, humanização e nota por notícia; inclui os fluxos e a instalação |
| `conteudo/localizacao` | [localizar-ptbr-en](conteudo/localizacao/localizar-ptbr-en/SKILL.md) | Localiza textos de português brasileiro para inglês americano natural, com compreensão obrigatória do contexto global, local e técnico-na... |
| `conteudo/localizacao` | [reforco-localizacao-en](conteudo/localizacao/reforco-localizacao-en/SKILL.md) | Second, mandatory step of every pt-BR to English localization: independent native-English editorial review of a COMPLETED English article... |
| `engenharia` | [estrutura-projeto-agentes](engenharia/estrutura-projeto-agentes/SKILL.md) | Use sempre que for criar, organizar ou orientar tarefas num projeto local para o Cursor ou outro agente de código: garante AGENTS.md na r... |
| `engenharia` | [instrucoes-para-cursor-local](engenharia/instrucoes-para-cursor-local/SKILL.md) | Use sempre que for mostrar, escrever ou executar código, scripts ou comandos de shell para o usuário: em vez de rodar, escreva instruções... |
| `engenharia` | [plan-and-breakdown](engenharia/plan-and-breakdown/SKILL.md) | Use when a feature, fix or technical goal must become a short spec plus ordered, testable tasks (usually .todo/ files for a local Cursor ... |
| `engenharia` | [pr-flow](engenharia/pr-flow/SKILL.md) | Use when the user asks to open, audit, review, merge or release a pull request; includes a short security checklist. |
| `engenharia` | [smoke-test-entrega](engenharia/smoke-test-entrega/SKILL.md) | Use quando o Hil pedir pra verificar uma entrega, disser que uma atualização de um projeto subiu, ou pedir ao PO pra montar ou atualizar ... |
| `midia/audio` | [audio-elevenlabs-tts](midia/audio/audio-elevenlabs-tts/SKILL.md) | Use when generating short narrations (≤3 min) with ElevenLabs TTS via the Áudio operator, including multi-account round-robin across hild... |
| `midia/audio` | [suno-music-jingle](midia/audio/suno-music-jingle/SKILL.md) | Use when a short song or jingle (e.g. for an Instagram post) must be created with the user's signed-in Suno account in the box browser, o... |
| `midia/imagem` | [image-style-presets](midia/imagem/image-style-presets/SKILL.md) | Use when choosing or applying image styles: advertising, anime/manga, realistic, comics/HQ, or kids illustration before generating. |
| `midia/imagem` | [image-visual-routing](midia/imagem/image-visual-routing/SKILL.md) | Use when creating images or game sprites. Only the Image operator generates. Routes SpriteCook, Pika, Leonardo, TensorArt, Krea, or Gener... |
| `midia/imagem` | [leonardo-ai](midia/imagem/leonardo-ai/SKILL.md) | Use ao gerar imagens no Leonardo.ai (app.leonardo.ai) pelo navegador da box com a conta ja logada. Nao serve para sprites de jogo. |
| `midia/imagem` | [leonardo-ai-prompts](midia/imagem/leonardo-ai-prompts/SKILL.md) | Use ao escrever o prompt para o Leonardo.ai: estrutura curta, texto na imagem, negativos, modelo e proporcao. |
| `midia/imagem` | [leonardo-ai-edicao-e-tokens](midia/imagem/leonardo-ai-edicao-e-tokens/SKILL.md) | Use no Leonardo.ai para tokens (saldo, custo, plano gratis) e para pos-edicao: upscale, remover fundo, Canvas, imagem de referencia. |
| `midia/imagem` | [tensorart](midia/imagem/tensorart/SKILL.md) | Use when generating images on TensorArt (tensor.art) via the signed-in box browser. Optional API path if an Access Key is configured late... |
| `midia/video` | [google-ai-studio-veo](midia/video/google-ai-studio-veo/SKILL.md) | Use when generating a short AI video with Veo — prefer Google Flow Veo 3.1 Fast as fallback; AI Studio Veo 3.1 when unlocked. Prefer Imag... |
| `midia/video` | [pixverse-video](midia/video/pixverse-video/SKILL.md) | Use when generating or iterating AI video on PixVerse via the box browser. Prefer image-to-video from an Image-agent still or an uploaded... |
| `midia/video` | [video-shorts-routing](midia/video/video-shorts-routing/SKILL.md) | Use when generating YouTube/IG Shorts (9:16) video clips. Only the Video operator generates. Defaults PixVerse image-to-video; Veo 3.1 on... |
| `operacao` | [opencode-cron-tarefas](operacao/opencode-cron-tarefas/SKILL.md) | Use quando o Hil pedir para criar, agendar, listar, buscar, alterar ou remover tarefas repetitivas (cron) para o agente OpenCode rodar co... |
| `operacao` | [opencode-notificacoes](operacao/opencode-notificacoes/SKILL.md) | Use quando for preciso avisar o Hil de algo muito importante ou registrar que uma tarefa de cron foi executada. Ensina o sistema central ... |
| `operacao` | [google-agenda-e-email](operacao/google-agenda-e-email/SKILL.md) | Use para ver ou criar compromissos na agenda do usuario e para buscar e ler e-mails dele (Google), pela API oficial, sem abrir o navegador. |
| `operacao` | [meus-arquivos](operacao/meus-arquivos/SKILL.md) | Use para guardar, ler, editar ou mostrar arquivos do usuario (relatorios, textos, imagens baixadas, prints) e para enviar imagem ou arquivo no chat. |
| `operacao` | [criar-fluxo](operacao/criar-fluxo/SKILL.md) | Use quando o usuario pedir para criar, mudar, listar ou apagar um fluxo de trabalho (receita passo a passo), ou quando uma tarefa se repetir e valer virar fluxo. |
| `operacao` | [senhas-no-cofre](operacao/senhas-no-cofre/SKILL.md) | Use para entrar em sites com e-mail, usuario, senha ou codigo 2FA do usuario sem ver nem pedir esses valores: caixa de texto no chat, cofre e digitacao direta no campo. |
| `operacao` | [escolher-skills](operacao/escolher-skills/SKILL.md) | Use quando a tarefa tem várias etapas e o agente precisa decidir quais skills e fluxos usar; traz o mapa curto por tipo de tarefa e aponta o catálogo completo. |
| `operacao` | [perfil-da-pessoa](operacao/perfil-da-pessoa/SKILL.md) | Use para ler ou manter a bio da pessoa (texto sobre quem ela é, no perfil dela no app) conforme se aprende coisas duráveis sobre ela. |
| `operacao` | [ponte-humana](operacao/ponte-humana/SKILL.md) | Use sempre que o Hil pedir algo que outro bot do ecossistema vai executar, incluindo regras ou tarefas novas nos projetos: como a Malfoyd... |
| `projetos/devotio` | [devotio-decisao-reformada](projetos/devotio/devotio-decisao-reformada/SKILL.md) | Use sempre que for decidir ou propor uma funcionalidade, uma permissão ou um papel no Devotio (quem pode o quê, quem lidera, se algo muda... |
| `projetos/devotio` | [devotio-valores-nao-changelog](projetos/devotio/devotio-valores-nao-changelog/SKILL.md) | Use ao escrever conteúdo institucional de um produto (ex.: Instagram e página LinkedIn do Devotio) sobre uma mudança ou funcionalidade no... |

## Regras

- Nada de senhas, chaves ou tokens aqui. Só nomes de variáveis de ambiente (`.env`).
- Mudou uma skill na biblioteca? Atualize o arquivo correspondente aqui no mesmo dia.

## Fluxos de trabalho (`fluxos/`)

Receitas passo a passo para leigos. Cada `.md` tem `titulo`, `quando` e passos numerados, com as skills do passo entre
parenteses. Instalacao no cerebro: `core/hermes/install_workflows.py` (z-bots). No app aparecem em **Fluxos de
trabalho**, onde o usuario liga e desliga cada um.

| Fluxo | Quando |
|---|---|
| [Preparar as contas de imagem](fluxos/preparar-contas-de-imagem.md) | ensinar a criar conta e deixar logado no Leonardo.AI e no TensorArt |
| [Gerar imagens](fluxos/gerar-imagens.md) | pedido de imagem, logo, arte ou ilustracao por IA |
| [Escrever post para redes sociais](fluxos/post-redes-sociais.md) | post ou legenda |
| [Escrever e-mail profissional](fluxos/email-profissional.md) | e-mail ou mensagem formal |
| [Resumir e organizar um texto](fluxos/resumir-e-organizar-texto.md) | resumo, topicos, lista de tarefas |
| [Resumir notícia com fonte e data](fluxos/resumir-noticia.md) | resumo, manchete ou card de notícia checada |
| [Escrever a desmistificação de uma notícia](fluxos/escrever-desmistificacao.md) | explicar o que um dado não quer dizer, sem alarme |
| [Definir o que fazer na notícia](fluxos/definir-acoes-da-noticia.md) | ações práticas e técnicas a aplicar no texto |
| [Avaliar notícias antes de publicar](fluxos/avaliar-noticias-antes-de-publicar.md) | nota por notícia, meta 9,8, e tabela final antes do ar |
| [Entrar numa conta Google](fluxos/entrar-no-google.md) | login no Google com e-mail e senha pelo cofre (sem o bot ver) |
| [Ler e resumir meus e-mails (Gmail)](fluxos/gmail.md) | ver, procurar, resumir ou responder e-mails pelo navegador do Computador; so le por padrao e pede confirmacao antes de enviar ou apagar |
| [Ver e organizar minha agenda (Google Agenda)](fluxos/google-agenda.md) | agenda, compromissos, horarios livres; criar ou mudar so com confirmacao, sem convidados |
