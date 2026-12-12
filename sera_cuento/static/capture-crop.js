/* Local editor: only the applied pixels become the file submitted by app.js. */
class CaptureCropper {
  constructor(dialog, onApply) {
    this.dialog = dialog;
    this.onApply = onApply;
    this.image = dialog.querySelector('#crop-source');
    this.stage = dialog.querySelector('#crop-stage');
    this.selection = dialog.querySelector('#crop-selection');
    this.applyButton = dialog.querySelector('#crop-apply');
    this.sizeLabel = dialog.querySelector('#crop-size');
    this.error = dialog.querySelector('#crop-error');
    this.fields = ['x', 'y', 'width', 'height'].map(key => dialog.querySelector(`#crop-${key}`));
    this.generation = 0;
    this.url = null;
    this.rect = null;
    this.busy = false;
    this.drag = null;
    this.fields.forEach(field => field.addEventListener('input', () => this.readFields()));
    dialog.querySelector('#crop-reset').addEventListener('click', () => this.resetSelection());
    this.applyButton.addEventListener('click', () => this.apply());
    dialog.addEventListener('close', () => this.release());
    this.selection.addEventListener('keydown', event => this.keyAdjust(event));
    this.stage.addEventListener('pointerdown', event => this.startDrag(event));
    this.stage.addEventListener('pointermove', event => this.moveDrag(event));
    this.stage.addEventListener('pointerup', event => this.endDrag(event));
    this.stage.addEventListener('pointercancel', () => this.cancelDrag());
    this.stage.addEventListener('lostpointercapture', () => this.cancelDrag());
  }

  async open(file) {
    if (!file || this.dialog.open) return;
    this.release();
    const generation = this.generation;
    this.file = file;
    this.error.hidden = true;
    this.image.hidden = true;
    this.selection.hidden = true;
    this.setBusy(true);
    this.sizeLabel.textContent = 'Preparando la captura…';
    this.dialog.showModal();
    this.url = URL.createObjectURL(file);
    this.image.src = this.url;
    try {
      await this.image.decode();
      if (!this.isCurrent(generation)) return;
      if (this.image.naturalWidth * this.image.naturalHeight > 12_000_000) {
        throw new Error('La captura supera los 12 millones de píxeles. Selecciona una más pequeña.');
      }
      this.image.hidden = false;
      this.setBusy(false);
      this.resetSelection();
    } catch (error) {
      if (!this.isCurrent(generation)) return;
      this.showError(error.message.startsWith('La captura supera') ? error.message : 'No pudimos abrir la captura. Cancela y selecciona otra imagen PNG o JPG.');
      this.setBusy(false);
    }
  }

  isCurrent(generation) { return this.dialog.open && generation === this.generation; }

  close() {
    if (this.dialog.open) this.dialog.close();
    this.release();
  }

  release() {
    this.generation++;
    this.cancelDrag();
    if (this.url) URL.revokeObjectURL(this.url);
    this.url = null;
    this.file = null;
    this.rect = null;
    this.image.removeAttribute('src');
    this.selection.hidden = true;
    this.dialog.returnValue = '';
    this.dialog.querySelector('#crop-gesture-status').textContent = '';
  }

  setBusy(busy) {
    this.busy = busy;
    this.fields.forEach(field => { field.disabled = busy || !this.rect; });
    this.selection.querySelectorAll('button').forEach(button => { button.disabled = busy || !this.rect; });
    this.dialog.querySelector('#crop-reset').disabled = busy || !this.rect;
    this.applyButton.disabled = busy || !this.hasCrop();
    this.applyButton.textContent = busy ? 'Preparando…' : 'Aplicar recorte';
    this.stage.setAttribute('aria-busy', String(busy));
  }

  hasCrop() {
    return this.rect && this.rect.width > 0 && this.rect.height > 0
      && (this.rect.x !== 0 || this.rect.y !== 0 || this.rect.width !== this.image.naturalWidth || this.rect.height !== this.image.naturalHeight);
  }

  resetSelection() {
    if (this.busy || !this.image.naturalWidth) return;
    this.rect = { x: 0, y: 0, width: this.image.naturalWidth, height: this.image.naturalHeight };
    this.fields[0].max = String(this.image.naturalWidth - 1);
    this.fields[1].max = String(this.image.naturalHeight - 1);
    this.fields[2].max = String(this.image.naturalWidth);
    this.fields[3].max = String(this.image.naturalHeight);
    this.setBusy(false);
    this.render(true);
  }

  render(writeFields) {
    if (!this.rect) return;
    const { x, y, width, height } = this.rect;
    const fullWidth = this.image.naturalWidth;
    const fullHeight = this.image.naturalHeight;
    this.selection.hidden = width < 1 || height < 1;
    this.selection.style.left = `${x / fullWidth * 100}%`;
    this.selection.style.top = `${y / fullHeight * 100}%`;
    this.selection.style.width = `${width / fullWidth * 100}%`;
    this.selection.style.height = `${height / fullHeight * 100}%`;
    if (writeFields) {
      [x, y, width, height].forEach((value, index) => { this.fields[index].value = String(value); });
    }
    this.sizeLabel.textContent = this.hasCrop()
      ? `Área que conservarás: ${width} × ${height} píxeles.`
      : 'Ajusta las esquinas para reducir el área; después puedes arrastrarla para moverla.';
    this.applyButton.disabled = this.busy || !this.hasCrop();
    this.error.hidden = true;
  }

  readFields() {
    if (this.busy || !this.rect) return;
    const values = this.fields.map(field => field.value === '' ? Number.NaN : Number(field.value));
    const [x, y, width, height] = values;
    const valid = values.every(Number.isInteger) && x >= 0 && y >= 0 && width >= 1 && height >= 1
      && x + width <= this.image.naturalWidth && y + height <= this.image.naturalHeight;
    if (!valid) {
      this.applyButton.disabled = true;
      this.sizeLabel.textContent = 'Ajusta las medidas: el área debe quedar dentro de la captura y tener al menos 1 × 1 píxel.';
      return;
    }
    this.rect = { x, y, width, height };
    this.render(false);
  }

  point(event) {
    const bounds = this.stage.getBoundingClientRect();
    return {
      x: Math.max(0, Math.min(this.image.naturalWidth, (event.clientX - bounds.left) / bounds.width * this.image.naturalWidth)),
      y: Math.max(0, Math.min(this.image.naturalHeight, (event.clientY - bounds.top) / bounds.height * this.image.naturalHeight))
    };
  }

  clamp(value, min, max) { return Math.max(min, Math.min(value, max)); }

  moveRect(rect, dx, dy) {
    return { ...rect, x: this.clamp(rect.x + dx, 0, this.image.naturalWidth - rect.width), y: this.clamp(rect.y + dy, 0, this.image.naturalHeight - rect.height) };
  }

  resizeRect(rect, corner, dx, dy) {
    const right = rect.x + rect.width;
    const bottom = rect.y + rect.height;
    const west = corner.endsWith('w');
    const north = corner.startsWith('n');
    const x = west ? this.clamp(rect.x + dx, 0, right - 1) : rect.x;
    const y = north ? this.clamp(rect.y + dy, 0, bottom - 1) : rect.y;
    const nextRight = west ? right : this.clamp(right + dx, rect.x + 1, this.image.naturalWidth);
    const nextBottom = north ? bottom : this.clamp(bottom + dy, rect.y + 1, this.image.naturalHeight);
    return { x, y, width: nextRight - x, height: nextBottom - y };
  }

  createRect(start, end) {
    const x = Math.min(this.image.naturalWidth - 1, Math.floor(Math.min(start.x, end.x)));
    const y = Math.min(this.image.naturalHeight - 1, Math.floor(Math.min(start.y, end.y)));
    return { x, y, width: Math.ceil(Math.max(start.x, end.x)) - x, height: Math.ceil(Math.max(start.y, end.y)) - y };
  }

  startDrag(event) {
    if (this.busy || !this.rect || event.button !== 0 || !event.isPrimary) return;
    event.preventDefault();
    const control = event.target.closest('[data-crop-action]');
    const action = control?.dataset.cropAction || (this.selection.contains(event.target) ? 'move' : 'create');
    if (control) control.focus({ preventScroll: true });
    this.drag = { pointerId: event.pointerId, action, start: this.point(event), screenStart: { x: event.clientX, y: event.clientY }, moved: false, previous: { ...this.rect } };
    this.stage.dataset.dragAction = action;
    this.stage.setPointerCapture(event.pointerId);
  }

  moveDrag(event) {
    if (!this.drag || this.drag.pointerId !== event.pointerId) return;
    if (!this.drag.moved) {
      if (Math.hypot(event.clientX - this.drag.screenStart.x, event.clientY - this.drag.screenStart.y) < 4) return;
      this.drag.moved = true;
    }
    const end = this.point(event);
    const { start, previous, action } = this.drag;
    const dx = Math.round(end.x - start.x);
    const dy = Math.round(end.y - start.y);
    if (action === 'move') this.rect = this.moveRect(previous, dx, dy);
    else if (action === 'create') this.rect = this.createRect(start, end);
    else this.rect = this.resizeRect(previous, action, dx, dy);
    this.render(true);
  }

  endDrag(event) {
    if (!this.drag || this.drag.pointerId !== event.pointerId) return;
    this.moveDrag(event);
    if (this.rect.width < 1 || this.rect.height < 1) this.rect = this.drag.previous;
    this.drag = null;
    delete this.stage.dataset.dragAction;
    this.render(true);
    this.announceSelection();
    if (this.stage.hasPointerCapture(event.pointerId)) this.stage.releasePointerCapture(event.pointerId);
  }

  cancelDrag() {
    if (!this.drag) return;
    const pointerId = this.drag.pointerId;
    this.rect = this.drag.previous;
    this.drag = null;
    delete this.stage.dataset.dragAction;
    if (this.stage.hasPointerCapture(pointerId)) this.stage.releasePointerCapture(pointerId);
    this.render(true);
  }

  keyAdjust(event) {
    const directions = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
    const control = event.target.closest('[data-crop-action]');
    if (!control || !Object.hasOwn(directions, event.key) || this.busy || !this.rect) return;
    event.preventDefault();
    const step = event.shiftKey ? 10 : 1;
    const [x, y] = directions[event.key];
    this.rect = control.dataset.cropAction === 'move'
      ? this.moveRect(this.rect, x * step, y * step)
      : this.resizeRect(this.rect, control.dataset.cropAction, x * step, y * step);
    this.render(true);
    this.announceSelection();
  }

  announceSelection() {
    const { x, y, width, height } = this.rect;
    this.dialog.querySelector('#crop-gesture-status').textContent = `Área de ${width} por ${height} píxeles, a ${x} píxeles de la izquierda y ${y} de arriba.`;
  }

  showError(message) {
    this.error.textContent = message;
    this.error.hidden = false;
  }

  async apply() {
    if (this.busy || this.applyButton.disabled || !this.hasCrop()) return;
    const generation = this.generation;
    const { x, y, width, height } = this.rect;
    this.setBusy(true);
    this.applyButton.textContent = 'Aplicando…';
    const canvas = document.createElement('canvas');
    try {
      canvas.width = width;
      canvas.height = height;
      const context = canvas.getContext('2d');
      if (!context) throw new Error('No pudimos recortar la imagen. Inténtalo de nuevo.');
      context.drawImage(this.image, x, y, width, height, 0, 0, width, height);
      const blob = await new Promise(resolve => canvas.toBlob(resolve, 'image/png'));
      if (!this.isCurrent(generation)) return;
      if (!blob) throw new Error('No pudimos crear la imagen recortada. Inténtalo de nuevo.');
      if (blob.size > 5 * 1024 * 1024) throw new Error('El recorte supera los 5 MiB. Elige un área más pequeña o cancela para cambiar la captura.');
      const stem = this.file.name.replace(/\.[^.]+$/, '').slice(0, 150);
      const file = new File([blob], `${stem}-recorte.png`, { type: 'image/png' });
      this.onApply(file);
      this.close();
    } catch (error) {
      if (this.isCurrent(generation)) this.showError(`${error.message} Tu captura no ha cambiado.`);
    } finally {
      canvas.width = 0;
      canvas.height = 0;
      if (this.isCurrent(generation)) this.setBusy(false);
    }
  }
}
