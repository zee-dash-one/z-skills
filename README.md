# z-skills

Biblioteca de skills do ecossistema de bots do Hil (Z-ONE). Cada pasta tem um `SKILL.md` com a skill completa.

Esta cópia versionada é a referência. Cada skill usada pelos bots aponta para o arquivo correspondente aqui.

**Para escolher o que usar em uma tarefa, comece pelo [Catálogo por tarefa](CATALOGO.md)**: ele agrupa skills e fluxos com links para os arquivos canônicos. O índice abaixo é o inventário por categoria. Quem não tem o catálogo à mão usa a skill `escolher-skills`(operacao/escolher-skills/SKILL.md), com o mapa curto e as regras de decisão.

**Como chegam aos bots.** Para os cérebros do CUBU (o Six, depois o da esposa), `z-server-01/scripts/cubu-chat-bot/cubu-brain-extras.py <container> [--box]` copia as skills, instala os fluxos (`fluxos/`) e **desliga as skills padrão do Hermes que mandam rodar comandos** (lista `NEEDS_TERMINAL`: o cérebro do CUBU não tem terminal; ex.: `google-workspace`). Esse script recusa as MALICEs; as skills do navegador das MALICEs vêm de `z-server-01/scripts/hermes/box-tools/skills/`. **Regras para escrever skills e fluxos:** curtas e só com o que o bot precisa; nomes e textos **sem o prefixo `cubu-`** (o filtro de saída do Thalamus os troca por "[detalhe interno omitido]"); assunto de ferramenta ou site fica só como skill, nunca no `SOUL.md`; nunca coloque senha, chave ou dado pessoal; a descrição (`description`) é o que faz o bot chamar a skill.

## Índice de skills

Cada skill aparece com link e, logo abaixo, um resumo de uma linha: o que ela faz e quando usar.

### `conteudo/textos`

**[abertura-forte](conteudo/textos/abertura-forte/SKILL.md)**

Escreve ou reescreve a abertura (1ª frase, 1º e 2º parágrafos) de artigo longo, ensaio ou post narrativo em pt-BR quando ela está morna ou não prende o leitor; roda depois de artigo-longo-narrativo e antes de sliding-narrative e humanizacao-textual.

**[artigo-longo-narrativo](conteudo/textos/artigo-longo-narrativo/SKILL.md)**

Escreve, revisa ou reescreve artigos longos para LinkedIn Artigos, Medium e blogs, em pt-BR ou inglês, em fases: artigo pronto, abertura com a abertura-forte (padrão) e humanização com a humanizacao-textual.

**[desmistificacao-noticias](conteudo/textos/desmistificacao-noticias/SKILL.md)**

Escreve ou revisa o campo "Desmistificação" de uma notícia (especialmente no Preparo Urbano) quando a manchete traz número parcial, suspeita ou recomendação que virou boato; corrige a interpretação errada com tom calmo, sem inventar fato.

**[dialectical-vector](conteudo/textos/dialectical-vector/SKILL.md)**

Framework genérico de engenharia de prosa para controlar a densidade estilística, a complexidade técnica e a transição narrativa por vetores de força.

**[humanizacao-textual](conteudo/textos/humanizacao-textual/SKILL.md)**

Etapa final obrigatória antes de entregar post de LinkedIn ou Instagram (inclusive legendas): marca traços de escrita de IA, reescreve sem perder nem inventar fatos e faz leitura final em voz alta.

**[narrative-architect](conteudo/textos/narrative-architect/SKILL.md)**

Engenharia narrativa para orquestrar obras completas e o ciclo de produção de capítulos, com grafo de ligações fortes e fracas, arcos de tensão em 6 a 8 partes e transições em degradê.

**[pait](conteudo/textos/pait/SKILL.md)**

Engenharia de prosa focada em lastro humano e densidade discreta, que funde a narrativa pessoal com a análise técnica sem perder a simplicidade do lar.

**[prompt-builder](conteudo/textos/prompt-builder/SKILL.md)**

Escreve, refina ou testa um prompt ou system prompt para outra LLM ou agente usar (não serve para geração de mídia).

**[qualidade-noticias](conteudo/textos/qualidade-noticias/SKILL.md)**

Testa, pontua e dá nota por notícia antes de publicar (ex.: 9,8/10) com a rubrica de 10 critérios e o avaliador incluído; não substitui a revisão humana.

**[reservo](conteudo/textos/reservo/SKILL.md)**

Confere a coleta, identifica pendências da MALICE e encaminha o próximo passo da fila do Preparo Urbano.

**[reservo-triagem](conteudo/textos/reservo-triagem/SKILL.md)**

Classifica as pautas do Portal, justifica divergências e confere o lote antes de fechar.

**[reservo-corte](conteudo/textos/reservo-corte/SKILL.md)**

Seleciona entradas e saídas por setor e confere os motivos das mudanças.

**[reservo-triplice](conteudo/textos/reservo-triplice/SKILL.md)**

Dá nota e parecer por campo e explica cada correção nos textos da MALICE.

**[reservo-estudos](conteudo/textos/reservo-estudos/SKILL.md)**

Confere os três estudos por edição, a cobertura dos modelos e a comparação com o Hil.

**[reservo-entrega](conteudo/textos/reservo-entrega/SKILL.md)**

Consolida os resultados da edição, as pendências e a passagem para a pré-publicação.

**[resumo-noticias](conteudo/textos/resumo-noticias/SKILL.md)**

Escreve ou revisa o resumo de uma notícia curta e checada (manchete, card de capa, boletim do Preparo Urbano): 3 a 5 frases com fonte e data explícitas, tom calmo e nenhum número inventado.

**[revisao-editorial-livro-ptbr](conteudo/textos/revisao-editorial-livro-ptbr/SKILL.md)**

Revisa livro, ebook, capítulo ou prova diagramada em pt-BR como uma editora: triagem, estrutural, linha, voz, copidesque e prova, com folha de estilo, log de consultas e entrega em .docx com controle de alterações; termina na humanizacao-textual.

**[sliding-narrative](conteudo/textos/sliding-narrative/SKILL.md)**

Engenharia de prosa para transições fluidas pelo modelo em degradê (A/AB -> B/BC -> C/CD), entre temas e capítulos, com modo reescrita para juntar num texto fluido um material que já existe em fragmentos.

**[stylistic-fusion](conteudo/textos/stylistic-fusion/SKILL.md)**

Aplica a voz narrativa do Hil, tirada das publicações dele, a textos técnicos: frases curtas e coloquiais, primeira pessoa, bastidor de projeto, reticências e fecho com pergunta simples.

**[tecnicas-acoes-noticias](conteudo/textos/tecnicas-acoes-noticias/SKILL.md)**

Escreve ou revisa o campo "O que fazer" / "Ações" de uma notícia de serviço: 2 a 5 passos verificáveis, com o canal oficial quando a fonte traz um.

**[writer-groq-routing](conteudo/textos/writer-groq-routing/SKILL.md)**

Escreve copy, rascunhos, títulos, threads ou transcrições via Groq, OpenRouter free ou SambaNova (operador Writer ou qualquer bot com o mesmo roteamento).

### `conteudo/localizacao`

**[localizar-ptbr-en](conteudo/localizacao/localizar-ptbr-en/SKILL.md)**

Localiza textos de pt-BR para inglês americano natural preservando fatos, voz e intenção; passo 1 da localização, e o resultado segue sempre para o reforco-localizacao-en.

**[reforco-localizacao-en](conteudo/localizacao/reforco-localizacao-en/SKILL.md)**

Passo 2 obrigatório de toda localização de pt-BR para inglês: revisão editorial independente, em inglês nativo, de um artigo em inglês já concluído pelo localizar-ptbr-en.

### `engenharia`

**[estrutura-projeto-agentes](engenharia/estrutura-projeto-agentes/SKILL.md)**

Cria, organiza ou orienta tarefas num projeto local para o Cursor ou outro agente de código, garantindo AGENTS.md na raiz, .todo/README.md e .docs/ referenciando uns aos outros.

**[instrucoes-para-cursor-local](engenharia/instrucoes-para-cursor-local/SKILL.md)**

Quando for mostrar, escrever ou executar código, scripts ou comandos para o usuário: em vez de rodar, escreve instruções .md em .todo/ para o Cursor local dele executar.

**[plan-and-breakdown](engenharia/plan-and-breakdown/SKILL.md)**

Transforma uma funcionalidade, correção ou objetivo técnico numa spec curta mais tarefas ordenadas e testáveis (em geral arquivos .todo/ para o Cursor local executar).

**[pr-flow](engenharia/pr-flow/SKILL.md)**

Padroniza nomes de branches e orienta a abertura, revisão, auditoria, merge e release de pull requests.

**[smoke-test-entrega](engenharia/smoke-test-entrega/SKILL.md)**

Verifica uma entrega quando o Hil pede ou diz que uma atualização subiu: o PO abre o site publicado e roda o roteiro de smoke test do projeto.

### `midia/audio`

**[audio-elevenlabs-tts](midia/audio/audio-elevenlabs-tts/SKILL.md)**

Gera narrações curtas (até 3 min) com ElevenLabs TTS pelo operador Áudio, inclusive rodízio entre as contas hilderney e zapfcoorp.

**[suno-ai](midia/audio/suno-ai/SKILL.md)**

Use ao gerar música no Suno (50 créditos/dia free, ~10 músicas).

**[suno-music-jingle](midia/audio/suno-music-jingle/SKILL.md)**

Cria música ou jingle curto (por exemplo, para post de Instagram) com a conta Suno logada no navegador da box, ou baixa a faixa gerada como MP3.

**[udio-ai](midia/audio/udio-ai/SKILL.md)**

Use ao gerar música no Udio (10 créditos/dia + 100/mês free).

### `midia/imagem`

**[ideogram-ai](midia/imagem/ideogram-ai/SKILL.md)**

Use ao gerar imagens com texto no Ideogram (créditos semanais free).

**[image-style-presets](midia/imagem/image-style-presets/SKILL.md)**

Escolhe ou aplica estilos de imagem antes de gerar: publicidade, anime/mangá, realista, quadrinhos/HQ ou ilustração infantil.

**[image-visual-routing](midia/imagem/image-visual-routing/SKILL.md)**

Roteia pedidos de imagem ou sprite de jogo para SpriteCook, Pika, Leonardo, TensorArt, Krea ou GenerateImage; só o operador Imagem gera.

**[krea-ai](midia/imagem/krea-ai/SKILL.md)**

Use ao gerar imagens no Krea.ai (100 units/dia free, realtime canvas).

**[leonardo-ai](midia/imagem/leonardo-ai/SKILL.md)**

Gera imagens no Leonardo.ai pelo navegador da box com a conta já logada; não serve para sprites de jogo.

**[leonardo-ai-edicao-e-tokens](midia/imagem/leonardo-ai-edicao-e-tokens/SKILL.md)**

No Leonardo.ai, cuida de tokens (saldo, custo, plano grátis) e de pós-edição: upscale, remover fundo, Canvas e imagem de referência.

**[leonardo-ai-prompts](midia/imagem/leonardo-ai-prompts/SKILL.md)**

Escreve o prompt para o Leonardo.ai: estrutura curta, texto na imagem, negativos, modelo e proporção.

**[tensorart](midia/imagem/tensorart/SKILL.md)**

Gera imagens no TensorArt pelo navegador da box logado, com caminho opcional por API se houver Access Key; não serve para sprites de jogo.

### `midia/video`

**[google-ai-studio-veo](midia/video/google-ai-studio-veo/SKILL.md)**

Gera vídeo curto com IA usando o Veo (Google Flow Veo 3.1 Fast como alternativa; AI Studio Veo 3.1 quando liberado), preferindo imagem do agente de Imagem quando a fidelidade importa.

**[pixverse-video](midia/video/pixverse-video/SKILL.md)**

Gera ou itera vídeo com IA no PixVerse pelo navegador da box, preferindo imagem-para-vídeo a partir de uma imagem do agente de Imagem ou enviada.

**[video-shorts-routing](midia/video/video-shorts-routing/SKILL.md)**

Gera clipes verticais (9:16) para YouTube/IG Shorts; só o operador Vídeo gera, com PixVerse imagem-para-vídeo como padrão e Veo 3.1 como alternativa.

### `operacao`

**[acesso-ao-pc](operacao/acesso-ao-pc/SKILL.md)**

Acha, lê e muda arquivos, cuida de projetos e roda comandos no computador que o usuário escolheu, com a permissão dele.

**[criar-fluxo](operacao/criar-fluxo/SKILL.md)**

Cria, muda, lista ou apaga um fluxo de trabalho (receita passo a passo) quando o usuário pede, ou quando uma tarefa se repete e vale virar fluxo.

**[escolher-skills](operacao/escolher-skills/SKILL.md)**

Decide quais skills e fluxos usar quando uma tarefa pede várias etapas (resumo, notícia, artigo, imagem, áudio, vídeo, pesquisa, arquivos, projeto ou operação); traz o mapa curto por tipo de tarefa e aponta o catálogo completo.

**[conectar-ferramentas](operacao/conectar-ferramentas/SKILL.md)**

Descobre qual ferramenta falta para um pedido, compara as opções, propõe a conexão, testa e retoma, sem pedir chave nem senha no chat.

**[fal-ai](operacao/fal-ai/SKILL.md)**

Use Fal.ai para image/video API (free daily runs, 1000+ modelos).

**[google-ai-studio](operacao/google-ai-studio/SKILL.md)**

Use para API Gemini grátis no Google AI Studio (15 req/min, 1.5M tokens/min).

**[google-agenda-e-email](operacao/google-agenda-e-email/SKILL.md)**

Vê ou cria compromissos na agenda do usuário e busca e lê os e-mails dele (Google), pela API oficial, sem abrir o navegador.

**[huggingface-router](operacao/huggingface-router/SKILL.md)**

Use HF Inference Providers router (OpenAI-compatível, fallback chain).

**[meus-arquivos](operacao/meus-arquivos/SKILL.md)**

Guarda, lê, edita ou mostra arquivos do usuário (relatórios, textos, imagens, prints) e envia imagem ou arquivo no chat.

**[opencode-cron-tarefas](operacao/opencode-cron-tarefas/SKILL.md)**

Cria, agenda, lista, busca, altera ou remove tarefas repetitivas (cron) do agente OpenCode como usuário melchior, incluindo o registro em JSON e a entrada no crontab.

**[opencode-notificacoes](operacao/opencode-notificacoes/SKILL.md)**

Avisa o Hil de algo muito importante ou registra que uma tarefa de cron rodou, pelo sistema central de notificações do OpenCode (SQLite, sininho do portal e push via ntfy).

**[perfil-da-pessoa](operacao/perfil-da-pessoa/SKILL.md)**

Lê ou mantém a bio da pessoa (o texto sobre quem ela é, no perfil dela no app) conforme aprende coisas duráveis sobre ela.

**[pesquisa-na-web](operacao/pesquisa-na-web/SKILL.md)**

Pesquisa na internet e lê páginas públicas (notícias, documentação, preços, clima, fatos que mudam), sem abrir o navegador.

**[ponte-humana](operacao/ponte-humana/SKILL.md)**

Quando o Hil pede algo que outro bot vai executar: como a Malfoyd esclarece o pedido, roteia para o bot certo, junta os resultados e devolve ao Hil.

**[roteamento-9router-e-radar](operacao/roteamento-9router-e-radar/SKILL.md)**

Guia de decisão e operação para combos do 9Router (Six, MALICE, OpenCode e API da Anima), integrando rankings do Huggin Radar e ferramentas do z-cockpit (`#/9router`) por tipo de tarefa.

**[servico-cloudflare](operacao/servico-cloudflare/SKILL.md)**

Consulta ou muda a conta Cloudflare do usuário (sites, DNS, Workers) pela conexão oficial.

**[servico-github](operacao/servico-github/SKILL.md)**

Lê ou muda issues, pull requests, arquivos e repositórios no GitHub do usuário pela conexão oficial.

**[servico-notion](operacao/servico-notion/SKILL.md)**

Procura, lê, cria e edita páginas e bases no Notion do usuário pela conexão oficial.

**[servico-supabase](operacao/servico-supabase/SKILL.md)**

Consulta um projeto Supabase do usuário (tabelas, erros, avisos); muda o banco só com pedido claro.

**[senhas-no-cofre](operacao/senhas-no-cofre/SKILL.md)**

Entra em sites com e-mail, usuário, senha ou código 2FA do usuário sem ver nem pedir esses valores, pela caixa de texto no chat, o cofre e a digitação direta no campo.

**[together-ai](operacao/together-ai/SKILL.md)**

Use Together AI para rodar modelos open-source (Llama, Qwen, DeepSeek) com free tier generoso.

**[cerebras](operacao/cerebras/SKILL.md)**

Use Cerebras para inferência ultra-rápida de Llama 3.1 70B/8B (free tier generoso).

**[fireworks-ai](operacao/fireworks-ai/SKILL.md)**

Use Fireworks AI para modelos open-source (Llama, Qwen, DeepSeek, Mixtral) com free tier.

**[nebius-ai](operacao/nebius-ai/SKILL.md)**

Use Nebius AI Studio para modelos open-source (Llama, Qwen, DeepSeek, FLUX) com free tier.

**[novita-ai](operacao/novita-ai/SKILL.md)**

Use Novita AI para LLM, image e video generation (free tier generoso, 1000+ modelos).

**[deepinfra](operacao/deepinfra/SKILL.md)**

Use DeepInfra para 100+ modelos open-source (Llama, Qwen, DeepSeek, FLUX, Whisper) com free tier.

**[replicate](operacao/replicate/SKILL.md)**

Use Replicate para rodar 1000+ modelos open-source via API (free tier, pay-per-second).

**[perplexity-api](operacao/perplexity-api/SKILL.md)**

Use Perplexity API (Sonar models) para busca + LLM com citações (free tier generoso).

**[moonshot-ai](operacao/moonshot-ai/SKILL.md)**

Use Moonshot AI (Kimi) para modelos de longo contexto (1M+ tokens) com free tier generoso.

### `projetos/devotio`

**[devotio-decisao-reformada](projetos/devotio/devotio-decisao-reformada/SKILL.md)**

Decide ou propõe funcionalidade, permissão ou papel no Devotio (quem pode o quê, quem lidera), partindo das comunidades reais da igreja e dos valores reformados tradicionais.

**[devotio-valores-nao-changelog](projetos/devotio/devotio-valores-nao-changelog/SKILL.md)**

Escreve conteúdo institucional de um produto (ex.: Instagram e LinkedIn do Devotio) sobre mudança ou funcionalidade nova, falando dos valores e motivos, nunca como log de mudanças.

## Regras

- Nada de senhas, chaves ou tokens aqui. Só nomes de variáveis de ambiente (`.env`).
- Mudou uma skill na biblioteca? Atualize o arquivo correspondente aqui no mesmo dia.

## Fluxos de trabalho (`fluxos/`)

Receitas passo a passo para leigos. Cada `.md` tem `titulo`, `quando` e passos numerados, com as skills do passo entre
parênteses. Instalacao no cerebro: `core/hermes/install_workflows.py` (z-bots). No app aparecem em **Fluxos de
trabalho**, onde o usuario liga e desliga cada um.

| Fluxo | Quando |
|---|---|
| [Preparar as contas de imagem](fluxos/preparar-contas-de-imagem.md) | ensinar a criar conta e deixar logado no Leonardo.AI e no TensorArt |
| [Gerar imagens](fluxos/gerar-imagens.md) | pedido de imagem, logo, arte ou ilustracao por IA |
| [Escrever post para redes sociais](fluxos/post-redes-sociais.md) | post ou legenda |
| [Escrever e-mail profissional](fluxos/email-profissional.md) | e-mail ou mensagem formal |
| [Resumir e organizar um texto](fluxos/resumir-e-organizar-texto.md) | resumo, topicos, lista de tarefas |
| [Fila de notícias do Preparo Urbano](fluxos/fila-noticias-preparo-urbano.md) | conduzir ou retomar a fila do Reservo e conferir os testes a cada fechamento |
| [Resumir notícia com fonte e data](fluxos/resumir-noticia.md) | resumo, manchete ou card de notícia checada |
| [Escrever a desmistificação de uma notícia](fluxos/escrever-desmistificacao.md) | explicar o que um dado não quer dizer, sem alarme |
| [Definir o que fazer na notícia](fluxos/definir-acoes-da-noticia.md) | ações práticas e técnicas a aplicar no texto |
| [Avaliar notícias antes de publicar](fluxos/avaliar-noticias-antes-de-publicar.md) | nota por notícia, meta 9,8, e tabela final antes do ar |
| [Entrar numa conta Google](fluxos/entrar-no-google.md) | login no Google com e-mail e senha pelo cofre (sem o bot ver) |
| [Ler e resumir meus e-mails (Gmail)](fluxos/gmail.md) | ver, procurar, resumir ou responder e-mails pelo navegador do Computador; so le por padrao e pede confirmacao antes de enviar ou apagar |
| [Ver e organizar minha agenda (Google Agenda)](fluxos/google-agenda.md) | agenda, compromissos, horarios livres; criar ou mudar so com confirmacao, sem convidados |