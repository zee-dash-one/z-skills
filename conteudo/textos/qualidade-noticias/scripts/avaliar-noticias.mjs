// Avaliador editorial das notícias da Edição #1.
// Rubrica explícita, determinística e auditável: dez critérios de 0 a 10.
// Nunca edita conteúdo; só lê dois JSONs e devolve notas. Uso:
//   node tools/avaliar-noticias.mjs [baseline.json] [melhorias.json]
// Meta do produto: nota >= 9,8 para cada notícia testada.

import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const BASELINE = 'conteudo/avaliacao-98/baseline-edicao-1.json';
const MELHORIAS = 'conteudo/avaliacao-98/melhorias-edicao-1.json';
const META = 9.8;

const CAMPOS = ['resumo', 'desmistificacao', 'acoes'];
const MESES = 'janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro';
const DIAS = 'segunda|terça|quarta|quinta|sexta|sábado|domingo|madrugada|manhã|tarde|noite';
const ALARME = ['urgente', 'pânico', 'alarme', 'catástrofe', 'caos', 'iminente',
  'apocalipse', 'última chance', 'emergência nacional', 'desastre total'];
const HEDGE = ['parcial', 'pode', 'ainda', 'local', 'região', 'regiao', 'município',
  'municipio', 'cidade', 'depende', 'específic', 'etapa', 'avaliad', 'indicador',
  'substitui', 'segue', 'tendência', 'trechos', 'rotina', 'prevenção', 'prevencao',
  'esclarec', 'geral', 'generalizada'];
const STOPWORDS = new Set(['o', 'a', 'os', 'as', 'no', 'na', 'nos', 'nas', 'em', 'um',
  'uma', 'uns', 'umas', 'e', 'se', 'que', 'ele', 'ela', 'eles', 'elas', 'à', 'ao', '']);
const TECNICA = ['confira', 'cadastre', 'ligue', 'fotografe', 'guarde', 'revise',
  'meça', 'anote', 'salve', 'consulte', 'verifique', 'compare', 'planeje',
  'escolha', 'reduza', 'evite', 'acompanhe', 'procure', 'combine', 'registre',
  'monte', 'mantenha', 'cobre', 'apresente', 'pergunte', 'acesse', 'suba',
  'abasteça', 'escreva', 'troque', 'priorize', 'congele', 'corte'];
const CANAL = ['40199', '199', 'defesa civil', 'site', 'portal', 'brasil participativo',
  'sedes', 'conab', 'ana', 'boletim', 'distribuidora', 'prefeitura', 'inmet', 'ibge',
  'ministério', 'ministerio', 'copel', 'wwf', 'diário oficial', 'diario oficial'];

export function normalizar(texto) {
  return String(texto ?? '').normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .toLowerCase().replace(/\s+/g, ' ').trim();
}

function numeros(texto) {
  // 08 (data ISO) e 8 (data em português) são o mesmo número.
  return (String(texto ?? '').match(/\d+(?:[.,]\d+)*/g) || [])
    .map((valor) => valor.replace(/^0+(?=\d)/, ''));
}

function frases(texto) {
  return String(texto ?? '').split(/(?<=[.!?])\s+(?=[A-ZÀ-ÉÍÓÚÂÊÔÃÕÇ])/)
    .map((s) => s.trim()).filter(Boolean);
}

function contem(texto, termos) {
  const alvo = normalizar(texto);
  return termos.filter((termo) => alvo.includes(normalizar(termo)));
}

function canais(texto) {
  const alvo = normalizar(texto);
  return CANAL.filter((canal) => alvo.includes(normalizar(canal)));
}

function scoreFidelidade(atual, proposta) {
  const permitidos = new Set(numeros([
    atual.titulo, atual.subtitulo, ...CAMPOS.map((c) => atual[c]),
    ...(atual.fontes || []).map((f) => f.data),
  ].join(' ')));
  const inventados = numeros(CAMPOS.map((c) => proposta[c]).join(' '))
    .filter((valor) => !permitidos.has(valor));
  return inventados.length ? Math.max(0, 10 - 5 * inventados.length) : 10;
}

function scoreFonte(atual, proposta) {
  const nomes = (atual.fontes || []).map((f) => f.nome);
  const alvo = normalizar(proposta.resumo);
  const encontrada = nomes.some((nome) => {
    const partes = normalizar(nome).split(' ').filter((p) => p.length >= 3);
    if (!partes.length) return false;
    return alvo.includes(normalizar(nome))
      || partes.some((parte) => alvo.includes(parte));
  });
  return encontrada ? 10 : 0;
}

function scoreData(_atual, proposta) {
  const regex = new RegExp(`\\b(${MESES}|${DIAS})\\b|\\d{1,2}/\\d{1,2}`, 'i');
  return regex.test(proposta.resumo) ? 10 : 0;
}

function scoreQuatrosW(atual, proposta) {
  const entidades = (atual.fontes || []).map((f) => f.nome)
    .map((nome) => normalizar(nome).split(' ')[0]).filter((p) => p.length >= 3);
  const ok = [
    frases(proposta.resumo).length >= 3,
    numeros(proposta.resumo).length > 0,
    contem(proposta.resumo, entidades).length > 0,
  ];
  return (10 * ok.filter(Boolean).length) / ok.length;
}

function scoreTom(_atual, proposta) {
  const encontrados = contem(CAMPOS.map((c) => proposta[c]).join(' '), ALARME);
  return encontrados.length ? Math.max(0, 10 - 5 * encontrados.length) : 10;
}

function scoreCorrecao(_atual, proposta) {
  const texto = proposta.desmistificacao;
  const negacao = /\bn[aã]o\b/i.test(texto);
  const correcao = contem(texto, ['significa', 'confirmação', 'garante', 'indica',
    'configura', 'repete', 'substitui', 'anuncia', 'diz', 'repasse', 'decreto',
    'representa', 'oficial', 'sazonal', 'desabastecimento', 'bloqueados']).length > 0;
  if (negacao && correcao) return 10;
  return negacao || correcao ? 5 : 0;
}

function scoreEscopo(_atual, proposta) {
  return contem(proposta.desmistificacao, HEDGE).length ? 10 : 0;
}

function scoreTecnica(_atual, proposta) {
  const texto = proposta.acoes;
  const passos = new Set(contem(texto, TECNICA));
  const verificavel = numeros(texto).length > 0 || canais(texto).length > 0;
  if (passos.size >= 2 && verificavel) return 10;
  if (passos.size >= 2 || verificavel) return 5;
  return 0;
}

function scoreOficial(atual, proposta) {
  const exigidos = canais(atual.acoes || '');
  const alvo = normalizar(proposta.acoes);
  if (!exigidos.length) return canais(proposta.acoes).length ? 10 : 0;
  const preservados = exigidos.filter((canal) => alvo.includes(normalizar(canal)));
  return (10 * preservados.length) / exigidos.length;
}

function scoreCoesao(_atual, proposta) {
  const falhas = [];
  const r = frases(proposta.resumo);
  const d = frases(proposta.desmistificacao);
  const a = frases(proposta.acoes);
  if (r.length < 3 || r.length > 7) falhas.push('resumo');
  if (d.length < 2 || d.length > 5) falhas.push('desm');
  if (a.length < 2 || a.length > 5) falhas.push('acoes');
  const todas = [...r, ...d, ...a];
  const medias = todas.map((f) => f.split(/\s+/).length);
  const media = medias.reduce((s, n) => s + n, 0) / medias.length;
  if (media > 30) falhas.push('frases-longas');
  for (const bloco of [r, d, a]) {
    // Artigos ("O", "A", "No") não contam como abertura repetida em português.
    const aberturas = bloco.map((f) => f.split(/\s+/)[0]?.toLowerCase())
      .filter((palavra) => !STOPWORDS.has(palavra));
    if (new Set(aberturas).size !== aberturas.length) falhas.push('abertura-repetida');
  }
  if (/[*_`#>]|[\u{1F300}-\u{1FAFF}]/u.test(CAMPOS.map((c) => proposta[c]).join(' '))) {
    falhas.push('markdown');
  }
  return Math.max(0, 10 - 2 * falhas.length);
}

export const CRITERIOS = [
  ['fidelidade', scoreFidelidade],
  ['fonte', scoreFonte],
  ['data', scoreData],
  ['4w', scoreQuatrosW],
  ['tom', scoreTom],
  ['correcao', scoreCorrecao],
  ['escopo', scoreEscopo],
  ['tecnica', scoreTecnica],
  ['oficial', scoreOficial],
  ['coesao', scoreCoesao],
];

export function avaliarNoticia(atual, proposta) {
  const notas = {};
  for (const [nome, funcao] of CRITERIOS) notas[nome] = funcao(atual, proposta);
  const total = Object.values(notas).reduce((s, n) => s + n, 0) / CRITERIOS.length;
  return { slug: proposta.slug, notas, total: Math.round(total * 100) / 100 };
}

export function avaliarConjunto(baseline, melhorias) {
  const indice = new Map((baseline.noticias || []).map((n) => [n.slug, n]));
  return (melhorias.noticias || []).map((proposta) => {
    const atual = indice.get(proposta.slug);
    if (!atual) throw new Error(`slug sem baseline: ${proposta.slug}`);
    return avaliarNoticia(atual, proposta);
  });
}

function main() {
  const baseline = JSON.parse(readFileSync(process.argv[2] || BASELINE, 'utf8'));
  const melhorias = JSON.parse(readFileSync(process.argv[3] || MELHORIAS, 'utf8'));
  const resultados = avaliarConjunto(baseline, melhorias);
  const nomes = CRITERIOS.map(([nome]) => nome.slice(0, 4).padEnd(5)).join('');
  console.log(`Notícia avaliada ${String(resultados.length).padStart(2)} · meta ${META.toFixed(1)}/10`);
  console.log(`slug${''.padEnd(42)} total  ${nomes}`);
  for (const r of resultados) {
    const curto = r.slug.length > 44 ? `${r.slug.slice(0, 43)}…` : r.slug;
    const notas = CRITERIOS.map(([nome]) => String(r.notas[nome].toFixed(0)).padEnd(5)).join('');
    console.log(`${curto.padEnd(46)} ${r.total.toFixed(2).padStart(5)}  ${notas}`);
  }
  const menor = Math.min(...resultados.map((r) => r.total));
  console.log(`menor nota: ${menor.toFixed(2)} / ${META.toFixed(1)} exigidos`);
  if (resultados.length !== 11) throw new Error('a edição precisa ter 11 notícias');
  if (menor < META) process.exitCode = 1;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main();
