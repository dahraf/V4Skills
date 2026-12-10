'use strict';

// Search mirrors plugin/server/search.py so the site, CLI and MCP server rank alike.

const TEXT = {
  en: {
    switchLang: 'فارسی', github: 'GitHub',
    title: 'What should your agent be able to do?',
    lede: 'Search agent skills, free coding agents, MCP servers and tools by the job you need done.',
    searchLabel: 'Search', placeholder: 'cut token usage, remember past sessions, test my UI…',
    kind: 'Kind', agent: 'Works with', any: 'Any', reviewedOnly: 'Reviewed only', more: 'Show more',
    allUses: 'All use cases', fewerUses: 'Fewer',
    useTitle: 'Use it from your agent', wayPlugin: 'Claude Code plugin', wayMcp: 'Any MCP client', wayFile: 'Plain files',
    wayFileText: 'Agents can read llms.txt, or one small JSON list per use case in index/tags/.',
    notice: 'Listed is not endorsed. “Discovered” means found on GitHub and not yet reviewed. Stars measure popularity, not quality or safety. Descriptions come from each project. Check the source and license before you install anything.',
    foot: 'MIT licensed. Suggest a resource or fix a listing on GitHub.',
    updated: d => `Index updated ${d}`,
    count: (n, total) => n === total ? `${total.toLocaleString('en')} resources` : `${n.toLocaleString('en')} of ${total.toLocaleString('en')} match`,
    empty: 'Nothing matches. Try fewer words, or pick a use case above.',
    loadError: 'The index could not be loaded. Reload the page, or browse it on GitHub.',
    stars: n => `★ ${n.toLocaleString('en')}`, noLicense: 'no license', status: { reviewed: 'Reviewed', pilot: 'V4Skills pilot', approved: 'Approved' },
    cost: { 'free-oss': 'free, open source', 'free-byok': 'free, bring your own model key', freemium: 'free tier', paid: 'paid', unknown: 'cost unknown' },
    flag: { 'rapid-star-growth': 'stars grew unusually fast', 'no-license': 'no license', 'review-caution': 'reviewed: use with care' },
    reviewNotes: n => n ? `Review notes (${n} caution${n > 1 ? 's' : ''})` : 'Review notes', reviewFile: 'Full review',
  },
  fa: {
    switchLang: 'English', github: 'گیت‌هاب',
    title: 'ایجنت شما باید چه کاری بلد باشد؟',
    lede: 'مهارت‌های ایجنت، ایجنت‌های برنامه‌نویسی رایگان، سرورهای MCP و ابزارها را بر اساس کاری که لازم دارید پیدا کنید.',
    searchLabel: 'جست‌وجو', placeholder: 'کاهش مصرف توکن، حافظه بین جلسه‌ها، تست رابط کاربری…',
    kind: 'نوع', agent: 'سازگار با', any: 'همه', reviewedOnly: 'فقط بررسی‌شده‌ها', more: 'نتایج بیشتر',
    allUses: 'همهٔ کاربردها', fewerUses: 'کمتر',
    useTitle: 'استفاده از داخل ایجنت', wayPlugin: 'پلاگین Claude Code', wayMcp: 'هر کلاینت MCP', wayFile: 'فایل ساده',
    wayFileText: 'ایجنت‌ها می‌توانند llms.txt یا فهرست کوچک JSON هر کاربرد را در index/tags/ بخوانند.',
    notice: 'آمدن در فهرست یعنی تأیید نیست. «پیداشده» یعنی در گیت‌هاب پیدا شده و هنوز بررسی نشده است. ستاره‌ها محبوبیت را نشان می‌دهند، نه کیفیت یا امنیت را. توضیح‌ها را خود پروژه‌ها نوشته‌اند. پیش از نصب، منبع و لایسنس را بررسی کنید.',
    foot: 'با لایسنس MIT. منبع پیشنهاد بدهید یا فهرست را در گیت‌هاب اصلاح کنید.',
    updated: d => `به‌روزرسانی فهرست: ${d}`,
    count: (n, total) => n === total ? `${total.toLocaleString('fa')} منبع` : `${n.toLocaleString('fa')} از ${total.toLocaleString('fa')} منبع`,
    empty: 'چیزی پیدا نشد. کلمه‌های کمتری بنویسید یا یکی از کاربردهای بالا را انتخاب کنید.',
    loadError: 'فهرست بارگذاری نشد. صفحه را دوباره باز کنید یا آن را در گیت‌هاب ببینید.',
    stars: n => `★ ${n.toLocaleString('fa')}`, noLicense: 'بدون لایسنس', status: { reviewed: 'بررسی‌شده', pilot: 'آزمایشی V4Skills', approved: 'تأییدشده' },
    cost: { 'free-oss': 'رایگان و متن‌باز', 'free-byok': 'رایگان، با کلید مدل خودتان', freemium: 'نسخهٔ رایگان دارد', paid: 'پولی', unknown: 'هزینه نامشخص' },
    flag: { 'rapid-star-growth': 'رشد غیرعادی ستاره', 'no-license': 'بدون لایسنس', 'review-caution': 'بررسی شد: با احتیاط' },
    reviewNotes: n => n ? `یادداشت بررسی (${n.toLocaleString('fa')} نکتهٔ احتیاط)` : 'یادداشت بررسی', reviewFile: 'متن کامل بررسی',
  },
};

const FA_LABELS = {
  'token-efficiency': 'کاهش توکن و هزینه', 'memory-learning': 'حافظه و یادگیری', 'context-retrieval': 'جست‌وجوی کد و کانتکست',
  'skill-discovery': 'پیدا کردن مهارت و ابزار', orchestration: 'هماهنگی چند ایجنت', 'model-routing': 'مسیریابی و مدل محلی',
  'prompt-engineering': 'پرامپت و دستورالعمل', planning: 'برنامه‌ریزی', 'code-review': 'بازبینی کد', testing: 'تست',
  debugging: 'دیباگ', frontend: 'فرانت‌اند', backend: 'بک‌اند و دیتابیس', mobile: 'موبایل', documentation: 'مستندسازی',
  'ui-ux-design': 'طراحی UI/UX', accessibility: 'دسترس‌پذیری', 'media-generation': 'تصویر، ویدیو و صدا',
  'browser-automation': 'اتوماسیون مرورگر', 'workflow-automation': 'خودکارسازی گردش کار', 'office-docs': 'اسناد اداری',
  'security-audit': 'بررسی امنیت', 'devops-deploy': 'دواپس و استقرار', observability: 'مانیتورینگ', 'web-research': 'جست‌وجو و تحقیق وب',
  'data-analysis': 'تحلیل داده', finance: 'مالی و بازار', 'product-management': 'مدیریت محصول', 'marketing-seo': 'بازاریابی و سئو', writing: 'نویسندگی',
  skill: 'مهارت', 'skill-collection': 'مجموعهٔ مهارت', 'mcp-server': 'سرور MCP', 'coding-agent': 'ایجنت برنامه‌نویسی',
  'agent-framework': 'فریم‌ورک ایجنت', plugin: 'پلاگین', 'cli-tool': 'ابزار خط فرمان', directory: 'فهرست و دایرکتوری',
  knowledge: 'راهنما', 'agent-app': 'اپ یا پلتفرم ایجنت',
};
const FEATURED = ['token-efficiency', 'memory-learning', 'context-retrieval', 'browser-automation', 'ui-ux-design', 'code-review', 'testing', 'security-audit', 'orchestration', 'model-routing'];
const PAGE = 25;
const TRUSTED = new Set(['reviewed', 'pilot', 'approved']);

const state = { lang: 'en', index: null, tag: '', shown: PAGE, allUses: false };
const $ = id => document.getElementById(id);

function normalize(text) {
  return String(text).toLowerCase().replace(/ي/g, 'ی').replace(/ك/g, 'ک').replace(/‌/g, ' ').replace(/[-_/]+/g, ' ');
}

function expandQuery(words, taxonomy) {
  const query = normalize(words.join(' '));
  const tags = new Set();
  for (const [tag, spec] of Object.entries(taxonomy.tags)) {
    const names = [tag.replace(/-/g, ' '), spec.label, ...(spec.aliases || [])];
    if (names.some(n => n && query.includes(normalize(n)))) tags.add(tag);
  }
  return [query.split(/\s+/).filter(t => t.length > 1), tags];
}

function find(index, words, { tag, kind, agent, reviewed }) {
  const [terms, aliasTags] = expandQuery(words, index.taxonomy);
  const out = [];
  for (const r of index.resources) {
    if (tag && !r.tags.includes(tag)) continue;
    if (kind && r.kind !== kind) continue;
    if (agent && !r.agents.includes(agent)) continue;
    if (reviewed && !TRUSTED.has(r.status)) continue;
    const hay = normalize([r.name, r.description, r.tags.join(' '), r.kind].join(' '));
    const textHits = terms.filter(t => hay.includes(t)).length;
    const tagHits = r.tags.filter(t => aliasTags.has(t)).length;
    if ((terms.length || aliasTags.size) && !(textHits || tagHits)) continue;
    out.push([3 * tagHits + 2 * textHits + (r.score || 0) / 3, r]);
  }
  out.sort((a, b) => b[0] - a[0] || a[1].id.localeCompare(b[1].id));
  return out.map(x => x[1]);
}

function label(key, fallback) {
  return state.lang === 'fa' && FA_LABELS[key] ? FA_LABELS[key] : fallback;
}

function el(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === 'text') node.textContent = v;
    else if (k.startsWith('on')) node.addEventListener(k.slice(2), v);
    else node.setAttribute(k, v);
  }
  for (const c of children) if (c) node.append(c);
  return node;
}

function safeUrl(url) {
  try {
    const u = new URL(url);
    return u.protocol === 'https:' && u.hostname === 'github.com' ? u.href : null;
  } catch { return null; }
}

function applyText() {
  const t = TEXT[state.lang];
  document.documentElement.lang = state.lang;
  document.documentElement.dir = state.lang === 'fa' ? 'rtl' : 'ltr';
  document.title = state.lang === 'fa' ? 'V4Skills: پیدا کردن مهارت، ایجنت و سرور MCP' : 'V4Skills: find agent skills, agents and MCP servers';
  for (const node of document.querySelectorAll('[data-i18n]')) {
    const value = t[node.dataset.i18n];
    if (typeof value === 'string') node.textContent = value;
  }
  for (const node of document.querySelectorAll('[data-i18n-placeholder]')) node.placeholder = t[node.dataset.i18nPlaceholder];
  if (state.index) $('updated').textContent = t.updated(state.index.generated_at);
}

function renderUses() {
  const tax = state.index.taxonomy;
  const counts = state.index.counts.by_tag;
  const keys = (state.allUses ? Object.keys(tax.tags) : FEATURED).filter(k => counts[k]);
  if (state.tag && !keys.includes(state.tag)) keys.unshift(state.tag);
  const box = $('uses');
  box.replaceChildren(...keys.map(k => el('button', {
    type: 'button', class: 'use', 'aria-pressed': String(state.tag === k),
    onclick: () => { state.tag = state.tag === k ? '' : k; state.shown = PAGE; update(); },
  }, el('bdi', { text: label(k, tax.tags[k].label) }), el('small', { text: counts[k].toLocaleString(state.lang) }))));
  const t = TEXT[state.lang];
  box.append(el('button', { type: 'button', class: 'use toggle', text: state.allUses ? t.fewerUses : t.allUses, onclick: () => { state.allUses = !state.allUses; renderUses(); } }));
}

function renderSelects() {
  const tax = state.index.taxonomy;
  const t = TEXT[state.lang];
  for (const [id, map] of [['kind', tax.kinds], ['agent', tax.agents]]) {
    const sel = $(id);
    const current = sel.value;
    sel.replaceChildren(el('option', { value: '', text: t.any }), ...Object.entries(map).map(([k, v]) => el('option', { value: k, text: label(k, v) })));
    sel.value = current;
  }
}

function renderResult(r) {
  const t = TEXT[state.lang];
  const tax = state.index.taxonomy;
  const url = safeUrl(r.repository);
  const name = url ? el('a', { class: 'result-name', href: url, rel: 'noopener noreferrer nofollow', target: '_blank', text: r.name }) : el('span', { class: 'result-name', text: r.name });
  const head = el('div', { class: 'result-head' }, name, el('span', { class: 'kind', text: label(r.kind, tax.kinds[r.kind] || r.kind) }));
  if (TRUSTED.has(r.status)) head.append(el('span', { class: 'trust', text: t.status[r.status] }));
  const facts = el('div', { class: 'facts' });
  if (r.stars) facts.append(el('span', { text: t.stars(r.stars) }));
  facts.append(el('span', { text: r.license || t.noLicense }));
  facts.append(el('span', { text: t.cost[r.cost] || r.cost }));
  for (const f of r.flags || []) {
    const key = f.split(':')[0];
    if (key !== 'no-license') facts.append(el('span', { class: 'flag', text: t.flag[key] || key }));
  }
  const tags = el('div', { class: 'tags' }, ...r.tags.map(k => el('button', {
    type: 'button', class: 'tag', text: label(k, tax.tags[k] ? tax.tags[k].label : k),
    onclick: () => { state.tag = k; state.shown = PAGE; update(); window.scrollTo({ top: 0, behavior: 'smooth' }); },
  })));
  const item = el('li', { class: 'result' }, head, el('p', { class: 'desc', dir: 'auto', text: r.description }), facts, tags);
  if (r.review) item.append(renderReview(r.review, t));
  return item;
}

function renderReview(review, t) {
  const cautions = review.cautions || [];
  const body = el('div', { class: 'review-body', dir: 'ltr', lang: 'en' }, el('p', { text: review.summary }));
  if (cautions.length) body.append(el('ul', {}, ...cautions.map(c => el('li', { text: c }))));
  if (/^registry\/reviews\/[a-z0-9._-]+\.json$/.test(review.file)) {
    body.append(el('a', { href: `https://github.com/dahraf/V4Skills/blob/main/${review.file}`, rel: 'noopener noreferrer', target: '_blank', dir: 'auto', text: `${t.reviewFile} (${review.commit.slice(0, 7)}, ${review.reviewed_at})` }));
  }
  return el('details', { class: 'review' }, el('summary', { text: t.reviewNotes(cautions.length) }), body);
}

function update() {
  if (!state.index) return;
  const t = TEXT[state.lang];
  const words = $('q').value.trim().split(/\s+/).filter(Boolean);
  const results = find(state.index, words, { tag: state.tag, kind: $('kind').value, agent: $('agent').value, reviewed: $('reviewed').checked });
  $('count').textContent = t.count(results.length, state.index.counts.total);
  const list = $('results');
  if (!results.length) {
    list.replaceChildren(el('li', { class: 'empty', text: t.empty }));
  } else {
    list.replaceChildren(...results.slice(0, state.shown).map(renderResult));
  }
  $('more').hidden = results.length <= state.shown;
  renderUses();
  const params = new URLSearchParams();
  if (words.length) params.set('q', words.join(' '));
  if (state.tag) params.set('use', state.tag);
  if (state.lang === 'fa') params.set('lang', 'fa');
  history.replaceState(null, '', params.toString() ? `?${params}` : location.pathname);
}

function setLang(lang) {
  state.lang = lang;
  try { localStorage.setItem('v4skills-lang', lang); } catch { /* private mode */ }
  applyText();
  if (state.index) { renderSelects(); update(); }
}

async function start() {
  const params = new URLSearchParams(location.search);
  let saved = null;
  try { saved = localStorage.getItem('v4skills-lang'); } catch { /* private mode */ }
  state.lang = params.get('lang') || saved || ((navigator.language || '').startsWith('fa') ? 'fa' : 'en');
  if (!TEXT[state.lang]) state.lang = 'en';
  $('q').value = params.get('q') || '';
  state.tag = params.get('use') || '';
  applyText();
  $('lang').addEventListener('click', () => setLang(state.lang === 'fa' ? 'en' : 'fa'));
  $('search-form').addEventListener('submit', e => e.preventDefault());
  let timer;
  $('q').addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(() => { state.shown = PAGE; update(); }, 120); });
  for (const id of ['kind', 'agent', 'reviewed']) $(id).addEventListener('change', () => { state.shown = PAGE; update(); });
  $('more').addEventListener('click', () => { state.shown += PAGE; update(); });
  try {
    const response = await fetch('index.json');
    if (!response.ok) throw new Error(String(response.status));
    state.index = await response.json();
  } catch {
    $('results').replaceChildren(el('li', { class: 'empty', text: TEXT[state.lang].loadError }));
    return;
  }
  if (state.tag && !state.index.taxonomy.tags[state.tag]) state.tag = '';
  applyText();
  renderSelects();
  update();
}

start();
