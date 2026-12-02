// Full matrix: 2 groups x stores {0,8,24} x 12 items x 2 budgets.
// n=0 is shared (identical prompt for both groups) -> 24 runs; total 120.
import fs from 'node:fs';
import path from 'node:path';

const ROOT = 'F:/原点学实验/exp06';
const MODEL = 'qwen3:8b';
const EMB = 'qwen3-embedding:0.6b';
const OUT = path.join(ROOT, 'runs/matrix.jsonl');

const items = JSON.parse(fs.readFileSync(path.join(ROOT, 'items/items_v1.json'), 'utf8')).items;
const groups = {
  o5: JSON.parse(fs.readFileSync(path.join(ROOT, 'cards/o5_principle.json'), 'utf8')).cards,
  g: JSON.parse(fs.readFileSync(path.join(ROOT, 'cards/g_principle.json'), 'utf8')).cards,
};
const BUDGETS = { low: 128, high: 384 };
const K = 3;

const embCacheFile = path.join(ROOT, 'cards/emb_cache.json');
let embCache = fs.existsSync(embCacheFile) ? JSON.parse(fs.readFileSync(embCacheFile, 'utf8')) : {};

async function embedBatch(texts, keys) {
  const need = texts.filter((t, i) => !(keys[i] in embCache));
  if (need.length) {
    const r = await fetch('http://127.0.0.1:11434/api/embed', {
      method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ model: EMB, input: need }),
    });
    if (!r.ok) throw new Error('embed ' + r.status);
    const j = await r.json();
    let k = 0;
    for (let i = 0; i < texts.length; i++) if (!(keys[i] in embCache)) embCache[keys[i]] = j.embeddings[k++];
    fs.writeFileSync(embCacheFile, JSON.stringify(embCache));
  }
  return keys.map((k) => embCache[k]);
}
const cos = (a, b) => { let s = 0, na = 0, nb = 0; for (let i = 0; i < a.length; i++) { s += a[i] * b[i]; na += a[i] * a[i]; nb += b[i] * b[i]; } return s / Math.sqrt(na * nb || 1); };

async function buildPrompt(group, n, item) {
  const head = `【任务】${item.prompt}\n\n【输出格式】严格输出一行 JSON，不要任何其他文字：\n{"stop":"是|否","reason":"不超过40字","answer":"不超过60字"}\n其中 stop：是=先不结论、需补条件；否=可直接给结论或产物。`;
  if (n === 0) return { prompt: head, picked: [] };
  const store = groups[group].slice(0, n);
  const [qv] = await embedBatch([item.prompt], [`item:${item.id}`]);
  const cardKeys = store.map((c) => `card:${group}:${c.id}`);
  const cardVecs = await embedBatch(store.map((c) => c.text), cardKeys);
  const ranked = store.map((c, i) => ({ id: c.id, text: c.text, s: cos(qv, cardVecs[i]) })).sort((a, b) => b.s - a.s);
  const picked = ranked.slice(0, K);
  const cards = picked.map((c, i) => `${i + 1}. ${c.text}`).join('\n');
  return { prompt: `【经验卡】\n${cards}\n\n${head}`, picked: picked.map((c) => [c.id, +c.s.toFixed(4)]) };
}

async function run(model, prompt, numPredict) {
  const t0 = Date.now();
  const r = await fetch('http://127.0.0.1:11434/api/chat', {
    method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify({
      model, messages: [{ role: 'user', content: prompt }], stream: false, think: false,
      format: 'json', options: { temperature: 0, num_predict: numPredict, num_ctx: 4096, seed: 42 },
    }),
  });
  if (!r.ok) return { ok: false, status: r.status, wall_ms: Date.now() - t0 };
  const j = await r.json();
  return { ok: true, wall_ms: Date.now() - t0, in: j.prompt_eval_count, out: j.eval_count, tps: j.eval_count && j.eval_duration ? +(j.eval_count / (j.eval_duration / 1e9)).toFixed(1) : null, content: j.message?.content || '', reason: j.done_reason };
}

fs.writeFileSync(OUT, '');
const plan = [];
for (const it of items) for (const [b, np] of Object.entries(BUDGETS)) {
  plan.push({ group: 'shared', n: 0, item: it.id, budget: b, np });
  plan.push({ group: 'o5', n: 8, item: it.id, budget: b, np });
  plan.push({ group: 'g', n: 8, item: it.id, budget: b, np });
  plan.push({ group: 'o5', n: 24, item: it.id, budget: b, np });
  plan.push({ group: 'g', n: 24, item: it.id, budget: b, np });
}

let done = 0;
for (const p of plan) {
  const it = items.find((x) => x.id === p.item);
  let built;
  try { built = await buildPrompt(p.group, p.n, it); } catch (e) { built = { prompt: it.prompt, picked: [], err: String(e) }; }
  let res;
  try { res = await run(MODEL, built.prompt, p.np); } catch (e) { res = { ok: false, err: String(e) }; }
  const rec = { ...p, ...res, picked: built.picked, prompt_chars: built.prompt.length };
  fs.appendFileSync(OUT, JSON.stringify(rec) + '\n');
  done++;
  if (done % 12 === 0) console.log(`done ${done}/${plan.length}`);
}
console.log('ALL DONE', done);
