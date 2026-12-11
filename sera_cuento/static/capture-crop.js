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
  }

  setBusy(busy) {
    this.busy = busy;
    this.fields.forEach(field => { field.disabled = busy || !this.rect; });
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
      : 'Marca un área más pequeña para recortar. También puedes usar el ajuste preciso.';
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

  startDrag(event) {
    if (this.busy || !this.rect || event.button !== 0 || !event.isPrimary) return;
    event.preventDefault();
    this.drag = { pointerId: event.pointerId, start: this.point(event), previous: { ...this.rect } };
    this.stage.setPointerCapture(event.pointerId);
  }

  moveDrag(event) {
    if (!this.drag || this.drag.pointerId !== event.pointerId) return;
    const end = this.point(event);
    const start = this.drag.start;
    const x = Math.min(this.image.naturalWidth - 1, Math.floor(Math.min(start.x, end.x)));
    const y = Math.min(this.image.naturalHeight - 1, Math.floor(Math.min(start.y, end.y)));
    this.rect = { x, y, width: Math.ceil(Math.max(start.x, end.x)) - x, height: Math.ceil(Math.max(start.y, end.y)) - y };
    this.render(true);
  }

  endDrag(event) {
    if (!this.drag || this.drag.pointerId !== event.pointerId) return;
    this.moveDrag(event);
    this.drag = null;
    if (this.stage.hasPointerCapture(event.pointerId)) this.stage.releasePointerCapture(event.pointerId);
  }

  cancelDrag() {
    if (!this.drag) return;
    this.rect = this.drag.previous;
    this.drag = null;
    this.render(true);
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
      if (!context) throw new Error('No se pudo preparar el recorte.');
      context.drawImage(this.image, x, y, width, height, 0, 0, width, height);
      const blob = await new Promise(resolve => canvas.toBlob(resolve, 'image/png'));
      if (!this.isCurrent(generation)) return;
      if (!blob) throw new Error('No se pudo generar el recorte. Puedes intentarlo de nuevo.');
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
