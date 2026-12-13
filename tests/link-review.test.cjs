const assert = require('node:assert/strict');
const test = require('node:test');
const vm = require('node:vm');
const fs = require('node:fs');
const path = require('node:path');

function fixture() {
  const context = { window: { addEventListener() {} }, document: { createElement: () => node() } };
  vm.createContext(context);
  vm.runInContext(fs.readFileSync(path.join(__dirname, '../sera_cuento/static/link-review.js'), 'utf8') + '\nthis.Review = LinkReview;', context);
  function node() {
    return { hidden: false, value: '', textContent: '', children: [],
      addEventListener() {}, setAttribute() {}, replaceChildren() { this.children = []; },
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
