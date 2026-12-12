/* Local, confirmed follow-up to an existing analysis. No target is made clickable. */
class LinkReview {
  constructor(root, csrfToken) {
    this.root = root;
    this.csrfToken = csrfToken;
    this.form = root.querySelector('form');
    this.address = root.querySelector('#link-address');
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
    this.form.addEventListener('submit', event => { event.preventDefault(); void this.submit(); });
    this.address.addEventListener('input', () => { this.invalidate(); this.updateProvenance(); });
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
    for (const field of [this.address]) field.setAttribute('aria-invalid', 'false');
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
      introduction = 'El análisis no se completó. Puedes pegar el enlace original para consultar sus reportes por separado; no recuperamos destinos ocultos de una captura.';
    }
    this.root.querySelector('#link-introduction').textContent = introduction;
    this.updateProvenance();
    this.root.open = this.items.length > 0;
  }

  updateProvenance() {
    const fromContent = this.items.includes(this.address.value);
    let provenance = 'Dirección introducida o corregida por ti. Consulta de reportes para la dirección que has introducido.';
    if (fromContent && this.isImage) {
      provenance = 'Dirección leída de la captura: puede contener errores. Amplía la imagen o pega el enlace original; no completamos caracteres ilegibles.';
    } else if (fromContent) {
      provenance = 'Dirección extraída del mensaje.';
    }
    this.provenance.textContent = provenance;
  }

  text(tag, value, className) {
    const element = document.createElement(tag);
    element.textContent = value;
    if (className) element.className = className;
    return element;
  }

  validate(data) {
    const types = new Set(['MALWARE', 'SOCIAL_ENGINEERING', 'UNWANTED_SOFTWARE', 'POTENTIALLY_HARMFUL_APPLICATION', 'OTRA_AMENAZA']);
    if (data?.version !== '2026-12-12.2' || data.proveedor !== 'Google Safe Browsing') return false;
    if (!['amenaza_reportada', 'sin_reportes'].includes(data.estado) || !Array.isArray(data.tipos)) return false;
    if (!data.tipos.every(value => types.has(value)) || (data.estado === 'amenaza_reportada') !== Boolean(data.tipos.length)) return false;
    const time = Date.parse(data.consultado_en);
    return Number.isFinite(time) && Date.now() - time >= -5000 && Date.now() - time < 1800000;
  }

  sourceLink(label, url) {
    const link = this.text('a', label);
    link.href = url;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    return link;
  }

  render(data, address, provenance) {
    const reported = data.estado === 'amenaza_reportada';
    this.result.dataset.status = data.estado;
    const heading = this.text('h4', reported ? 'Este enlace tiene una amenaza reportada' : 'No se encontraron reportes de amenazas');
    heading.tabIndex = -1;
    const explanation = reported
      ? 'Google Safe Browsing identifica posibles amenazas asociadas a esta dirección.'
      : 'Google Safe Browsing no devolvió alertas para esta dirección en la consulta. Un enlace nuevo o aún no detectado también puede ser peligroso.';
    const action = reported
      ? 'No abras el enlace ni introduzcas datos o hagas pagos. Accede al servicio desde su aplicación o escribiendo su dirección conocida.'
      : 'No uses este resultado como autorización para entrar. Si el mensaje pide claves, códigos o dinero, verifica la petición desde la aplicación del servicio o con un contacto que ya conozcas.';
    this.result.append(heading, this.text('p', explanation));
    if (reported) {
      const labels = {MALWARE: 'Posible software malicioso', SOCIAL_ENGINEERING: 'Posible phishing o engaño', UNWANTED_SOFTWARE: 'Posible software no deseado', POTENTIALLY_HARMFUL_APPLICATION: 'Posible aplicación dañina', OTRA_AMENAZA: 'Otra amenaza reportada'};
      const list = document.createElement('ul');
      for (const type of data.tipos) list.append(this.text('li', labels[type]));
      this.result.append(list);
    }
    this.result.append(this.text('h5', 'Qué hacer ahora'), this.text('p', action));
    const details = document.createElement('details');
    details.className = 'link-technical';
    details.append(this.text('summary', 'Dirección consultada y alcance'));
    details.append(this.text('p', address, 'link-confirmed-address'), this.text('p', provenance, 'link-provenance'));
    const time = new Intl.DateTimeFormat('es-PA', {dateStyle: 'medium', timeStyle: 'short'}).format(new Date(data.consultado_en));
    details.append(this.text('p', `Consulta a Google Safe Browsing: ${time}. Puede reutilizarse temporalmente una respuesta vigente para evitar consultas repetidas.`));
    details.append(this.text('p', 'No abrimos la página ni comprobamos su contenido, disponibilidad, redirecciones o destinos ocultos. El servicio puede omitir amenazas o señalar páginas por error.'));
    details.append(this.sourceLink('Qué significan phishing y engaño', 'https://developers.google.com/search/docs/monitor-debug/security/social-engineering'));
    details.append(this.text('p', ' '));
    details.append(this.sourceLink('Qué significa software malicioso', 'https://developers.google.com/search/docs/monitor-debug/security/malware'));
    this.result.append(details);
    if (reported) {
      this.result.append(this.sourceLink('Advisory provided by Google', 'https://safebrowsing.google.com/'));
    } else {
      this.result.append(this.text('p', 'Fuente consultada: Google Safe Browsing.', 'link-provenance'));
    }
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
    body.set('confirmado', 'si');
    try {
      const response = await fetch(this.form.action, { method: 'POST', body, credentials: 'same-origin', signal: controller.signal, headers: { Accept: 'application/json' } });
      const data = await response.json();
      if (sequence !== this.sequence) return;
      if (!response.ok) {
        this.showError([403, 413, 422, 429, 503].includes(response.status) && typeof data.mensaje === 'string' ? data.mensaje : 'No pudimos completar la revisión. Puedes reintentar; no se comprobó la disponibilidad de la página.');
      } else if (this.validate(data)) this.render(data, address, provenance);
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
