const assert = require('node:assert/strict');
const test = require('node:test');
const vm = require('node:vm');
const fs = require('node:fs');
const path = require('node:path');

function fixture() {
  const context = { window: { addEventListener() {} }, URL, fetch() { throw new Error('Unexpected network before confirmation'); }, document: { createElement: () => node() } };
  vm.createContext(context);
  vm.runInContext(fs.readFileSync(path.join(__dirname, '../sera_cuento/static/link-review.js'), 'utf8') + '\nthis.Review = LinkReview;', context);
  function node() {
    return { hidden: false, value: '', textContent: '', children: [], listeners: new Map(),
      addEventListener(type, handler) { this.listeners.set(type, handler); }, setAttribute() {}, replaceChildren() { this.children = []; },
      append(item) { this.children.push(item); }, reset() {}, focus() {} };
  }
  const section = node();
  const nodes = new Map();
  const root = { open: false, closest: () => section, querySelector(selector) {
    if (!nodes.has(selector)) nodes.set(selector, node());
    return nodes.get(selector);
  } };
  const review = new context.Review(root, () => 'test-only-csrf');
  return { review, section, nodes, root };
}

test('no URL means no section for text, image or technical failure', () => {
  for (const data of [{ origen: 'texto', enlaces_detectados: [] }, { origen: 'imagen' },
    { estado_analisis: 'fallo_tecnico' }, { enlaces_detectados: ['', 'A', null, '   '] }]) {
    const { review, section, root } = fixture();
    review.prepare(data, false);
    assert.equal(section.hidden, true);
    assert.equal(root.open, false);
    assert.equal(review.candidates.children.length, 0);
  }
});

test('detected literal URL reveals editable confirmation and image viewer', () => {
  const { review, section, root, nodes } = fixture();
  review.prepare({ origen: 'imagen', enlaces_detectados: ['https://example.com/'] }, true);
  assert.equal(section.hidden, false);
  assert.equal(root.open, true);
  assert.equal(review.address.value, 'https://example.com/');
  assert.equal(nodes.get('#link-enlarge').hidden, false);
  assert.equal(nodes.get('#link-review-title').textContent, 'Encontramos un enlace');
  assert.equal(review.candidates.children.at(-1).value, 'manual');
});

test('new result without URLs clears former lookup, aborts it and hides its section', () => {
  const { review, section, root } = fixture();
  review.prepare({ enlaces_detectados: ['https://example.com/'] }, false);
  let aborted = false;
  review.controller = { abort() { aborted = true; } };
  review.result.children = ['old result'];
  review.prepare({ enlaces_detectados: [] }, false);
  assert.equal(aborted, true);
  assert.equal(section.hidden, true);
  assert.equal(root.open, false);
  assert.equal(review.result.children.length, 0);
  assert.equal(review.result.hidden, true);
});

test('reset hides section, and multiple detected addresses preserve selection', () => {
  const { review, section, nodes } = fixture();
  review.prepare({ enlaces_detectados: ['www.example.com', 'https://example.org/', 'www.example.com'] }, false);
  assert.equal(review.items.length, 2);
  assert.equal(nodes.get('#link-review-title').textContent, 'Encontramos enlaces');
  review.reset();
  assert.equal(section.hidden, true);
  assert.equal(review.items.length, 0);
});


test('bare domain reveals an editable HTTPS proposal without a lookup', () => {
  const { review, section, root } = fixture();
  review.prepare({ origen: 'texto', nivel_riesgo: 'bajo', enlaces_detectados: ['xnxx.com'] }, false);
  assert.equal(section.hidden, false);
  assert.equal(root.open, true);
  assert.equal(review.candidates.children[0].textContent, 'xnxx.com');
  assert.equal(review.address.value, 'https://xnxx.com');
  assert.match(review.provenance.textContent, /HTTPS/);
});

test('image bare domain retains the image confirmation and enlargement', () => {
  const { review, section, nodes } = fixture();
  review.prepare({ origen: 'imagen', enlaces_detectados: ['example.com/ruta?a=1'] }, true);
  assert.equal(section.hidden, false);
  assert.equal(review.address.value, 'https://example.com/ruta?a=1');
  assert.equal(nodes.get('#link-enlarge').hidden, false);
  assert.match(review.provenance.textContent, /captura/);
  assert.match(review.provenance.textContent, /HTTPS/);
});

test('changing a candidate preserves HTTP and proposes HTTPS for www and bare domains', () => {
  const { review } = fixture();
  review.prepare({ enlaces_detectados: ['example.com', 'http://example.org/ruta', 'www.example.net'] }, false);
  review.candidates.value = '1';
  review.candidates.listeners.get('change')();
  assert.equal(review.address.value, 'http://example.org/ruta');
  assert.doesNotMatch(review.provenance.textContent, /Se propone HTTPS/);
  review.candidates.value = '2';
  review.candidates.listeners.get('change')();
  assert.equal(review.address.value, 'https://www.example.net');
  review.candidates.value = 'manual';
  review.candidates.listeners.get('change')();
  assert.equal(review.address.value, '');
});

test('invalid candidates stay hidden instead of becoming HTTPS addresses', () => {
  for (const value of ['persona@example.com', 'javascript:alert(1)', 'ftp://example.com', 'example .com', 'A', 'example.com:99999']) {
    const { review, section } = fixture();
    review.prepare({ enlaces_detectados: [value] }, false);
    assert.equal(section.hidden, true, value);
  }
});

test('manual edits are retained and reset clears a previous bare address', () => {
  const { review, section } = fixture();
  review.prepare({ enlaces_detectados: ['example.com'] }, false);
  review.address.value = 'http://example.com';
  review.address.listeners.get('input')();
  assert.equal(review.address.value, 'http://example.com');
  assert.equal(review.provenance.textContent, 'Dirección que has introducido.');
  review.prepare({ enlaces_detectados: [] }, false);
  assert.equal(section.hidden, true);
});


test('existing www punctuation stays editable rather than disappearing', () => {
  const { review, section } = fixture();
  review.prepare({ enlaces_detectados: ['www.example.com;'] }, false);
  assert.equal(section.hidden, false);
  assert.equal(review.candidates.children[0].textContent, 'www.example.com;');
  assert.equal(review.address.value, 'https://www.example.com;');
});
