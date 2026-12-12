/* Local, confirmed follow-up to an existing analysis. No target is made clickable. */
class LinkReview {
  constructor(root, csrfToken) {
    this.root = root;
    this.csrfToken = csrfToken;
    this.form = root.querySelector('form');
    this.address = root.querySelector('#link-address');
    this.entity = root.querySelector('#link-entity');
    this.candidates = root.querySelector('#link-candidates');
    this.result = root.querySelector('#link-review-result');
    this.error = root.querySelector('#link-error');
    this.progress = root.querySelector('#link-progress');
    this.button = root.querySelector('#link-submit');
    this.provenance = root.querySelector('#link-provenance');
    this.sequence = 0;
    this.controller = null;
    this.items = [];
    this.isImage = false;
    this.references = {
      banco_general: ['Banco General', 'bgeneral.com', 'https://www.bgeneral.com/personas/seguridad/'],
      banistmo: ['Banistmo', 'banistmo.com', 'https://www.banistmo.com/personas'],
      caja_ahorros: ['Caja de Ahorros', 'cajadeahorros.com.pa', 'https://www.cajadeahorros.com.pa/'],
      utp: ['Universidad Tecnológica de Panamá', 'utp.ac.pa', 'https://utp.ac.pa/inicio']
    };
    this.form.addEventListener('submit', event => { event.preventDefault(); void this.submit(); });
    this.address.addEventListener('input', () => { this.invalidate(); this.updateProvenance(); });
    this.entity.addEventListener('change', () => this.invalidate());
    this.candidates.addEventListener('change', () => {
      this.invalidate();
      this.address.value = this.items[Number(this.candidates.value)] || '';
      if (this.candidates.value === 'manual') this.address.value = '';
      this.updateProvenance();
      this.address.focus();
    });
    this.form.addEventListener('invalid', event => event.target.setAttribute('aria-invalid', 'true'), true);
    this.form.addEventListener('input', event => {
      if (event.target.validity?.valid) event.target.setAttribute('aria-invalid', 'false');
    });
    window.addEventListener('pagehide', () => this.reset());
  }

  invalidate() {
    this.sequence++;
    this.controller?.abort();
    this.controller = null;
    this.result.hidden = true;
    this.result.replaceChildren();
    this.error.hidden = true;
    this.error.textContent = '';
    this.progress.hidden = true;
    this.button.disabled = false;
    this.form.setAttribute('aria-busy', 'false');
  }

  reset() {
    this.invalidate();
    this.root.open = false;
    this.form.reset();
    this.items = [];
    this.candidates.replaceChildren();
    for (const field of [this.address, this.entity]) field.setAttribute('aria-invalid', 'false');
  }

  prepare(data, canEnlarge) {
    this.reset();
    this.isImage = data.origen === 'imagen';
    this.items = Array.isArray(data.enlaces_detectados)
      ? [...new Set(data.enlaces_detectados.filter(value => typeof value === 'string' && value.length <= 2048))].slice(0, 8) : [];
    for (const [index, address] of this.items.entries()) {
      const option = document.createElement('option');
      option.value = String(index);
      option.textContent = address;
      this.candidates.append(option);
    }
    const manual = document.createElement('option');
    manual.value = 'manual';
    manual.textContent = 'Pegar otra dirección';
    this.candidates.append(manual);
    this.root.querySelector('#link-candidate-field').hidden = !this.items.length;
    this.root.querySelector('#link-enlarge').hidden = !canEnlarge;
    this.address.value = this.items[0] || '';
    let introduction = 'No se detectó una dirección completa. Puedes pegar el enlace original si lo tienes. Una captura no revela el destino de botones o enlaces ocultos.';
    if (this.items.length) {
      introduction = 'Encontramos direcciones en el contenido. Elige una y comprueba que esté completa antes de revisarla.';
    } else if (data.estado_analisis === 'fallo_tecnico') {
      introduction = 'El análisis no se completó. Puedes pegar el enlace original para revisar su estructura por separado; no recuperamos destinos ocultos de una captura.';
    }
    this.root.querySelector('#link-introduction').textContent = introduction;
    this.updateProvenance();
    this.root.open = this.items.length > 0;
  }

  updateProvenance() {
    const fromContent = this.items.includes(this.address.value);
    let provenance = 'Dirección introducida o corregida por ti. Revisaremos esta dirección, sin afirmar que coincide con el contenido analizado.';
    if (fromContent && this.isImage) {
      provenance = 'Dirección leída de la captura: puede contener errores. Amplía la imagen o pega el enlace original; no completamos caracteres ilegibles.';
    } else if (fromContent) {
      provenance = 'Dirección encontrada en el texto. Contrástala con el mensaje original.';
    }
    this.provenance.textContent = provenance;
  }

  text(tag, value, className) {
    const element = document.createElement(tag);
    element.textContent = value;
    if (className) element.className = className;
    return element;
  }

  validate(data, entity) {
    const isText = value => typeof value === 'string' && value.length <= 4096;
    if (data?.estado !== 'revisado' || data.version !== '2026-12-12.1' || !isText(data.advertencia)) return false;
    const structure = data.estructura;
    const comparison = data.comparacion;
    if (!structure || !comparison || !isText(structure.host) || !structure.host || !isText(structure.ruta)) return false;
    if (!(structure.protocolo === null || ['http', 'https'].includes(structure.protocolo))) return false;
    if (!(structure.puerto === null || Number.isInteger(structure.puerto))) return false;
    if (!Number.isInteger(structure.cantidad_parametros) || structure.cantidad_parametros < 0 || typeof structure.tiene_fragmento !== 'boolean') return false;
    if (comparison.entidad_id !== entity || !['coincide', 'no_coincide', 'sin_referencia'].includes(comparison.estado) || !isText(comparison.explicacion)) return false;
    if (entity === 'otra') {
      if (comparison.referencia !== null || comparison.estado !== 'sin_referencia') return false;
    } else {
      const reference = this.references[entity];
      if (!reference || comparison.referencia?.dominio !== reference[1] || comparison.referencia?.fuente !== reference[2] || comparison.referencia?.revisado_en !== '2026-12-12') return false;
    }
    return Array.isArray(data.observaciones) && data.observaciones.length <= 12 && data.observaciones.every(item => item && isText(item.titulo) && isText(item.explicacion));
  }

  render(data, address, provenance) {
    const comparison = data.comparacion;
    const titles = { coincide: 'Coincide con el dominio de referencia', no_coincide: 'No coincide con el dominio de referencia', sin_referencia: 'Sin referencia para comparar' };
    const heading = this.text('h4', titles[comparison.estado]);
    heading.tabIndex = -1;
    this.result.append(heading, this.text('p', comparison.explicacion));
    this.result.append(this.text('p', provenance, 'link-provenance'), this.text('p', address, 'link-confirmed-address'));
    const structure = data.estructura;
    const definition = document.createElement('dl');
    const rows = [['Servidor del enlace (host)', structure.host]];
    if (comparison.referencia) {
      rows.push(['Dominio documentado de referencia', comparison.referencia.dominio]);
      if (structure.subdominio_de_referencia !== null) rows.push(['Subdominio bajo la referencia', structure.subdominio_de_referencia || 'Ninguno']);
    }
    for (const [label, value] of rows) definition.append(this.text('dt', label), this.text('dd', value));
    this.result.append(definition);
    const technical = document.createElement('details');
    technical.className = 'link-technical';
    technical.append(this.text('summary', 'Ver estructura y observaciones'));
    const technicalData = document.createElement('dl');
    const technicalRows = [
      ['Protocolo escrito', structure.protocolo || 'No especificado'],
      ['Puerto', structure.puerto === null ? 'No especificado' : String(structure.puerto)],
      ['Ruta', structure.ruta],
      ['Parámetros', `${structure.cantidad_parametros}; sus valores no se muestran`],
      ['Fragmento después de #', structure.tiene_fragmento ? 'Presente; su contenido no se muestra' : 'No presente']
    ];
    for (const [label, value] of technicalRows) technicalData.append(this.text('dt', label), this.text('dd', value));
    technical.append(technicalData);
    for (const note of data.observaciones) technical.append(this.text('h5', note.titulo), this.text('p', note.explicacion));
    if (comparison.referencia) {
      const reference = this.references[comparison.entidad_id];
      const link = this.text('a', `Fuente oficial: ${reference[0]}`);
      link.href = reference[2];
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      technical.append(link, this.text('p', 'Referencia revisada el 12 de diciembre de 2026. La fuente se abre en otra pestaña.', 'link-provenance'));
    }
    this.result.append(technical, this.text('p', data.advertencia, 'link-review-limits'));
    this.result.hidden = false;
    heading.focus({ preventScroll: true });
  }

  showError(message) {
    this.error.textContent = message;
    this.error.hidden = false;
    this.error.focus({ preventScroll: true });
  }

  async submit() {
    if (this.controller || !this.form.reportValidity()) return;
    this.invalidate();
    const sequence = this.sequence;
    const address = this.address.value;
    const entity = this.entity.value;
    const provenance = this.provenance.textContent;
    const controller = new AbortController();
    this.controller = controller;
    this.button.disabled = true;
    this.progress.hidden = false;
    this.form.setAttribute('aria-busy', 'true');
    const timer = setTimeout(() => controller.abort(), 25000);
    const body = new FormData();
    body.set('csrf_token', this.csrfToken());
    body.set('direccion', address);
    body.set('entidad', entity);
    body.set('confirmado', 'si');
    try {
      const response = await fetch(this.form.action, { method: 'POST', body, credentials: 'same-origin', signal: controller.signal, headers: { Accept: 'application/json' } });
      const data = await response.json();
      if (sequence !== this.sequence) return;
      if (!response.ok) {
        this.showError([403, 413, 422, 429, 503].includes(response.status) && typeof data.mensaje === 'string' ? data.mensaje : 'No pudimos completar la revisión. Puedes reintentar; no se comprobó la disponibilidad de la página.');
      } else if (this.validate(data, entity)) this.render(data, address, provenance);
      else this.showError('No recibimos una revisión válida. La dirección se conserva para que puedas reintentar.');
    } catch {
      if (sequence === this.sequence) this.showError('No pudimos completar la revisión por un problema técnico. Puedes reintentar; esto no significa que la página haya sido eliminada.');
    } finally {
      clearTimeout(timer);
      if (sequence === this.sequence) {
        this.controller = null;
        this.progress.hidden = true;
        this.button.disabled = false;
        this.form.setAttribute('aria-busy', 'false');
      }
    }
  }
}
