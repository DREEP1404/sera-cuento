const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, '..', 'sera_cuento', 'static', 'capture-crop.js'), 'utf8');
const Cropper = vm.runInNewContext(`${source}\nCaptureCropper;`);
const editor = Object.create(Cropper.prototype);
editor.image = { naturalWidth: 600, naturalHeight: 400 };
const original = { x: 100, y: 80, width: 200, height: 160 };
const plain = value => ({ ...value });

for (const [corner, expected] of [
  ['nw', { x: 120, y: 90, width: 180, height: 150 }],
  ['ne', { x: 100, y: 90, width: 220, height: 150 }],
  ['sw', { x: 120, y: 80, width: 180, height: 170 }],
  ['se', { x: 100, y: 80, width: 220, height: 170 }]
]) {
  test(`${corner}: dragging adjusts its corner and anchors the opposite corner`, () => {
    assert.deepEqual(plain(editor.resizeRect(original, corner, 20, 10)), expected);
    assert.deepEqual(original, { x: 100, y: 80, width: 200, height: 160 });
  });
}

test('moving preserves size and clamps the entire area to the image', () => {
  assert.deepEqual(plain(editor.moveRect(original, 12, -8)), { x: 112, y: 72, width: 200, height: 160 });
  assert.deepEqual(plain(editor.moveRect(original, -10000, -10000)), { x: 0, y: 0, width: 200, height: 160 });
  assert.deepEqual(plain(editor.moveRect(original, 10000, 10000)), { x: 400, y: 240, width: 200, height: 160 });
});

test('corners cannot cross or produce empty/out-of-bounds pixels, even at extreme offsets', () => {
  for (const corner of ['nw', 'ne', 'sw', 'se']) {
    for (const dx of [-10000, 10000]) for (const dy of [-10000, 10000]) {
      const actual = editor.resizeRect(original, corner, dx, dy);
      assert.ok(actual.x >= 0 && actual.y >= 0);
      assert.ok(actual.width >= 1 && actual.height >= 1);
      assert.ok(actual.x + actual.width <= 600 && actual.y + actual.height <= 400);
      assert.equal(corner.endsWith('w') ? actual.x + actual.width : actual.x, corner.endsWith('w') ? 300 : 100);
      assert.equal(corner.startsWith('n') ? actual.y + actual.height : actual.y, corner.startsWith('n') ? 240 : 80);
    }
  }
});
