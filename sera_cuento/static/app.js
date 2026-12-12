(() => {
  'use strict';
  const form = document.getElementById('analysis-form');
  const text = document.getElementById('texto');
  const image = document.getElementById('imagen');
  const submit = document.getElementById('submit-button');
  const errorBox = document.getElementById('form-error');
  const resultRegion = document.getElementById('result-region');
  const content = document.getElementById('result-content');
  const main = document.getElementById('contenido');
  const inputRegion = document.getElementById('input-region');
  const loadingRegion = document.getElementById('loading-region');
  const progress = document.getElementById('progress');
  let previewUrl = null;
  let activeCapture = null;
  let originalCapture = null;
  const cropButton = document.getElementById('image-crop');
  const restoreButton = document.getElementById('image-restore');
  const cropper = new CaptureCropper(document.getElementById('capture-crop'), file => {
    if (inFlight) return;
    originalCapture ??= getCaptureFile();
    activeCapture = file;
    clearError();
    clearResult();
    updatePreview();
    cropButton.focus();
  });

  function getCaptureFile() { return activeCapture || image.files[0] || null; }
  function discardCapture() {
    activeCapture = null;
    originalCapture = null;
    image.value = '';
  }

  cropButton.addEventListener('click', () => {
    if (inFlight) return;
    cropper.open(getCaptureFile()).catch(() => {
      cropper.close();
      showError('No pudimos abrir el editor de recorte. Tu captura no ha cambiado. Puedes intentarlo de nuevo.');
    });
  });
  restoreButton.addEventListener('click', () => {
    if (inFlight || !originalCapture) return;
    activeCapture = null;
    clearError();
    clearResult();
    updatePreview();
    cropButton.focus();
  });
  const viewer = document.getElementById('capture-viewer');
  const viewerImage = document.getElementById('capture-viewer-image');
  const captureZone = document.getElementById('capture-zone');
  const captureNotice = document.getElementById('capture-privacy');

  function showCaptureNotice() {
    captureNotice.hidden = false;
    image.setAttribute('aria-describedby', 'capture-privacy-description image-help file-description');
  }

  document.getElementById('capture-privacy-dismiss').addEventListener('click', () => {
    captureNotice.hidden = true;
    image.setAttribute('aria-describedby', 'image-help file-description');
    (previewUrl ? document.getElementById('image-change') : image).focus();
  });
  // Each page visit starts fresh, including restoration from the back/forward cache.
  window.addEventListener('pageshow', () => {
    showCaptureNotice();
    // Browsers can restore the chosen mode; keep the entry panels in sync.
    if (main.dataset.view === 'entry') updateMode();
  });

  function closeViewer() {
    if (viewer.open) viewer.close();
    viewerImage.removeAttribute('src');
    document.getElementById('capture-viewer-filename').textContent = '';
  }

  document.querySelectorAll('[data-capture-viewer]').forEach(button => {
    button.addEventListener('click', () => {
      if (!previewUrl || inFlight) return;
      viewerImage.src = previewUrl;
      document.getElementById('capture-viewer-filename').textContent = getCaptureFile().name;
      viewer.showModal();
      viewer.querySelector('.capture-viewer-stage').scrollTop = 0;
    });
  });
  viewer.addEventListener('close', () => {
    // Native dialog restores focus and handles Escape; only release the view here.
    viewerImage.removeAttribute('src');
    document.getElementById('capture-viewer-filename').textContent = '';
    viewer.returnValue = '';
  });
  const linkReview = new LinkReview(document.getElementById('link-review'), () => form.elements.csrf_token.value);
  const riskLabels = { bajo: 'Bajo', medio: 'Medio', alto: 'Alto', indeterminado: 'Indeterminado' };
  const stateLabels = { evaluado: 'Análisis del contenido', evidencia_insuficiente: 'Falta información', fallo_tecnico: 'No se pudo completar el análisis' };
  let inFlight = false;

  function setView(view) {
    if (view === 'entry' && main.dataset.view === 'result') showCaptureNotice();
    main.dataset.view = view;
    inputRegion.hidden = view !== 'entry';
    loadingRegion.hidden = view !== 'loading';
    resultRegion.hidden = view !== 'result';
    document.querySelectorAll('.intro-column, .examples-support, .process-strip, .limits-note, .service-status')
      .forEach(element => { element.hidden = view !== 'entry'; });
    if (view !== 'entry') window.scrollTo({ top: 0, behavior: 'instant' });
  }

  function clearResult() {
    closeViewer();
    linkReview.reset();
    content.hidden = true;
    setView('entry');
    document.querySelectorAll('.processing-details').forEach(detail => { detail.open = false; });
    document.getElementById('risk-label').textContent = '';
    delete document.getElementById('risk-banner').dataset.risk;
    delete document.querySelector('.result-overview').dataset.risk;
    document.getElementById('findings').replaceChildren();
    document.getElementById('recommendations').replaceChildren();
    document.getElementById('result-image-preview').hidden = true;
    document.getElementById('result-image').removeAttribute('src');
  }

  function clearPreview() {
    cropper.close();
    closeViewer();
    captureZone.classList.remove('has-capture');
    document.getElementById('capture-empty').hidden = false;
    image.hidden = false;
    document.getElementById('image-preview').hidden = true;
    restoreButton.hidden = true;
    document.getElementById('capture-edit-status').textContent = '';
    document.getElementById('image-preview-img').removeAttribute('src');
    document.getElementById('result-image-preview').hidden = true;
    document.getElementById('result-image').removeAttribute('src');
    if (previewUrl) URL.revokeObjectURL(previewUrl);
    previewUrl = null;
  }

  function updatePreview() {
    clearPreview();
    const file = getCaptureFile();
    if (!file || file.size > 5 * 1024 * 1024 || !['image/png', 'image/jpeg'].includes(file.type)) return;
    previewUrl = URL.createObjectURL(file);
    document.getElementById('image-preview-img').src = previewUrl;
    document.getElementById('image-preview').hidden = false;
    document.getElementById('capture-empty').hidden = true;
    image.hidden = true;
    captureZone.classList.add('has-capture');
    document.getElementById('file-description').textContent = file.name;
    restoreButton.hidden = !activeCapture;
    document.getElementById('capture-edit-status').textContent = activeCapture ? 'Recorte preparado. Se enviará la imagen que ves aquí.' : '';
  }

  function clearError() { errorBox.hidden = true; errorBox.textContent = ''; }
  function showError(message) { errorBox.textContent = message; errorBox.hidden = false; errorBox.focus(); }

  function updateMode() {
    const useImage = form.elements.modo.value === 'imagen';
    document.getElementById('text-panel').hidden = useImage;
    document.getElementById('image-panel').hidden = !useImage;
    text.disabled = useImage;
    text.required = !useImage;
    image.disabled = !useImage;
    image.required = useImage;
    clearPreview();
    if (useImage) updatePreview();
    clearError();
    clearResult();
  }

  function setBusy(busy) {
    inFlight = busy;
    submit.disabled = busy;
    form.setAttribute('aria-busy', String(busy));
    if (busy) {
      const useImage = form.elements.modo.value === 'imagen';
      document.getElementById('loading-heading').textContent = useImage
        ? 'Estamos analizando tu captura' : 'Estamos analizando tu mensaje';
      progress.textContent = 'Revisamos el texto y las posibles señales de estafa. Esto puede tardar unos segundos.';
      setView('loading');
      document.getElementById('loading-heading').focus({ preventScroll: true });
    }
    document.getElementById('submit-label').textContent = busy ? 'Analizando…' : 'Analizar mensaje';
    form.querySelectorAll('input[name="modo"]').forEach(input => { input.disabled = busy; });
    text.readOnly = busy;
    if (form.elements.modo.value === 'imagen') image.disabled = busy;
    document.getElementById('clear-button').disabled = busy;
    document.getElementById('image-remove').disabled = busy;
    document.getElementById('image-change').disabled = busy;
    cropButton.disabled = busy;
    restoreButton.disabled = busy;
  }

  function stringList(value) { return Array.isArray(value) && value.every(item => typeof item === 'string'); }
  function validResult(data) {
    return data && Object.hasOwn(stateLabels, data.estado_analisis) && Object.hasOwn(riskLabels, data.nivel_riesgo)
      && (data.estado_analisis === 'evaluado' ? data.nivel_riesgo !== 'indeterminado' : data.nivel_riesgo === 'indeterminado')
      && typeof data.causa === 'string' && typeof data.advertencia === 'string'
      && ['texto', 'imagen'].includes(data.origen) && stringList(data.recomendaciones)
      && Array.isArray(data.hallazgos) && data.hallazgos.every(finding => finding && ['indicador', 'evidencia', 'explicacion', 'limitaciones', 'recomendacion'].every(key => typeof finding[key] === 'string'));
  }

  // Only documented, fixed references can become links; never URLs from the message.
  const findingSources = {
    F01: ['NIST: Phish Scale', 'https://www.nist.gov/publications/nist-phish-scale-user-guide'],
    F02: ['FTC: cómo evitar una estafa', 'https://consumer.ftc.gov/articles/how-avoid-scam'],
    F03: ['FTC: códigos de verificación', 'https://consumer.ftc.gov/consumer-alerts/2024/03/whats-verification-code-why-would-someone-ask-me-it?page=0'],
    F04: ['Tu Balboa con Sentido: protección de cuentas', 'https://www.tubalboaconsentido.gob.pa/blog/como-proteger-tus-cuentas-bancarias-del-fraude-digital/'],
    F05: ['Policía Nacional: alerta de enlaces fraudulentos', 'https://www.policia.gob.pa/27983-alerta-por-link-fraudulento-enviado-por-whatsapp-que-puede-robar-los-datos-personales-y-bancarios.php'],
    F07: ['Berkeley: Why Phishing Works', 'https://www.ischool.berkeley.edu/research/publications/2006/why-phishing-works'],
    F10: ['Caja de Ahorros: seguridad bancaria', 'https://www.cajadeahorros.com.pa/recomendaciones-seguridad-bancaria/'],
    F11: ['Banco General: seguridad de banca móvil', 'https://www.bgeneral.com/personas/banca-movil/'],
    F12: ['Banistmo: actualización de datos', 'https://www.banistmo.com/personas/actualizacion-de-datos'],
    F13: ['RFC 3986: sintaxis de direcciones', 'https://www.rfc-editor.org/rfc/rfc3986.html'],
    F14: ['Python: interpretación de direcciones', 'https://docs.python.org/3.12/library/urllib.parse.html'],
    F15: ['tldextract: sufijos de dominios', 'https://github.com/john-kurkowski/tldextract']
  };
  const findingLabels = {
    'I-01': 'Solicitud de contraseñas o códigos', 'I-02': 'Pago previo para recibir un premio',
    'I-03': 'Presión para actuar con urgencia', 'I-04': 'Identidad que conviene verificar',
    'I-05': 'Dirección o enlace que conviene revisar', 'I-06': 'Condiciones de pago preocupantes',
    'I-07': 'Beneficio extraordinario condicionado', 'I-08': 'Contradicciones en el contexto'
  };

  function resultText(tag, value, className) {
    const node = document.createElement(tag);
    node.textContent = value;
    if (className) node.className = className;
    return node;
  }

  if (!('name' in document.createElement('details'))) {
    document.getElementById('findings').addEventListener('toggle', event => {
      const opened = event.target;
      if (!opened.matches('details.finding') || !opened.open) return;
      for (const other of document.querySelectorAll('#findings > details.finding')) {
        if (other !== opened) other.open = false;
      }
    }, true);
  }

  function renderFinding(finding) {
    const article = document.createElement('details');
    article.className = 'finding';
    article.name = 'analysis-signals';
    article.append(resultText('summary', findingLabels[finding.indicador] || 'Señal que conviene revisar'));
    const body = document.createElement('div');
    body.className = 'finding-body';
    body.append(resultText('blockquote', finding.evidencia), resultText('p', finding.explicacion, 'finding-explanation'));
    body.append(resultText('p', `Qué hacer: ${finding.recomendacion}`, 'finding-recommendation'));
    const details = document.createElement('details');
    details.className = 'finding-context';
    details.append(resultText('summary', 'Límites y fuentes'), resultText('p', finding.limitaciones));
    const references = Array.isArray(finding.fuentes) ? [...new Set(finding.fuentes)].filter(id => Object.hasOwn(findingSources, id)) : [];
    if (references.length) {
      details.append(resultText('p', 'Estas fuentes fundamentan el criterio; no verifican este mensaje.'));
      const sources = document.createElement('ul');
      for (const id of references) {
        const item = document.createElement('li');
        const [title, url] = findingSources[id];
        const link = resultText('a', title);
        link.href = url;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        item.append(link);
        sources.append(item);
      }
      details.append(sources);
    } else {
      details.append(resultText('p', 'No se adjuntaron referencias para esta señal.'));
    }
    body.append(details);
    article.append(body);
    return article;
  }

  function renderResult(data) {
    const banner = document.getElementById('risk-banner');
    banner.dataset.risk = data.nivel_riesgo;
    document.querySelector('.result-overview').dataset.risk = data.nivel_riesgo;
    document.getElementById('risk-caption').textContent = data.estado_analisis === 'evaluado' ? 'Nivel de riesgo' : stateLabels[data.estado_analisis];
    document.getElementById('risk-label').textContent = riskLabels[data.nivel_riesgo];
    const reasonTitle = document.getElementById('result-reason-title');
    reasonTitle.hidden = data.estado_analisis !== 'evaluado';
    reasonTitle.textContent = data.estado_analisis === 'evaluado'
      ? `¿Por qué aparece riesgo ${riskLabels[data.nivel_riesgo].toLowerCase()}?` : '';
    for (const [id, value] of [['result-cause', data.causa], ['result-explanation', data.explicacion]]) {
      const paragraph = document.getElementById(id);
      paragraph.textContent = typeof value === 'string' ? value : '';
      paragraph.hidden = !paragraph.textContent.trim();
    }
    document.getElementById('result-protection').textContent = data.origen === 'imagen' ? (data.estado_analisis === 'fallo_tecnico' ? 'El procesamiento de la captura no se completó. La imagen puede haberse enviado a Gemini antes del fallo; no se garantiza ocultar datos visibles.' : 'La captura se envió a Gemini antes de proteger el texto. Revisa la evidencia: la transcripción visual puede contener errores.') : data.datos_protegidos
      ? 'La evidencia mostrada corresponde al texto preparado: se enmascararon algunos datos. Esta protección no garantiza anonimización completa.'
      : 'La evidencia corresponde al texto preparado. Revisa que no hayas incluido datos personales: la protección automática puede omitirlos.';
    document.getElementById('result-origin').textContent = data.origen === 'imagen' ? 'Entrada: texto extraído por IA de una captura; puede contener errores de transcripción.' : 'Entrada: texto pegado o escrito.';
    if (data.origen === 'imagen' && previewUrl) {
      document.getElementById('result-image').src = previewUrl;
      document.getElementById('result-image-preview').hidden = false;
    }
    const findings = document.getElementById('findings');
    findings.replaceChildren();
    for (const finding of data.hallazgos) findings.append(renderFinding(finding));
    findings.querySelector('.finding')?.setAttribute('open', '');
    if (data.hallazgos.length === 0) {
      const note = document.createElement('p');
      note.className = 'no-findings';
      note.textContent = data.estado_analisis === 'evaluado'
        ? 'No se identificaron señales preocupantes en el contenido evaluado. Esto no verifica su legitimidad.'
        : 'No hay hallazgos de contenido validados para mostrar.';
      findings.append(note);
    }
    const recommendations = document.getElementById('recommendations');
    recommendations.replaceChildren();
    for (const recommendation of data.recomendaciones) {
      const li = document.createElement('li');
      li.textContent = recommendation;
      recommendations.append(li);
    }
    document.getElementById('recommendations-section').hidden = data.recomendaciones.length === 0;
    document.getElementById('result-warning').textContent = data.advertencia + (data.nivel_riesgo === 'bajo' && !data.advertencia.toLowerCase().includes('bajo no significa') ? ' Un riesgo bajo no significa que el mensaje sea seguro.' : '');
    linkReview.prepare(data, data.origen === 'imagen' && Boolean(previewUrl));
    content.hidden = false;
    setView('result');
    document.getElementById('result-heading').focus({ preventScroll: true });
  }

  form.querySelectorAll('input[name="modo"]').forEach(input => input.addEventListener('change', updateMode));
  text.addEventListener('input', () => {
    document.getElementById('character-count').textContent = text.value.length.toLocaleString('es-PA') + ' / 6.000';
    clearError();
    clearResult();
  });
  document.getElementById('image-change').addEventListener('click', () => {
    if (!inFlight) image.click();
  });
  document.getElementById('image-preview-img').addEventListener('error', () => {
    if (!previewUrl) return;
    discardCapture();
    document.getElementById('file-description').textContent = '';
    clearPreview();
    showError('No pudimos mostrar la captura. Selecciona otra imagen PNG o JPG.');
  });
  image.addEventListener('change', () => {
    activeCapture = null;
    originalCapture = image.files[0] || null;
    const file = getCaptureFile();
    document.getElementById('file-description').textContent = file ? file.name : '';
    clearError();
    clearResult();
    updatePreview();
  });
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (inFlight || document.getElementById('capture-crop').open) return;
    clearError();
    clearResult();
    const useImage = form.elements.modo.value === 'imagen';
    if (!useImage && (!text.value.trim() || text.value.length > 6000)) {
      showError('Escribe un mensaje de hasta 6.000 caracteres para analizar.'); return;
    }
    if (useImage) {
      const file = getCaptureFile();
      if (!file) { showError('Selecciona una captura PNG o JPG.'); return; }
      if (file.size > 5 * 1024 * 1024) { showError('La captura supera los 5 MiB. Selecciona una más pequeña.'); return; }
      if (!['image/png', 'image/jpeg'].includes(file.type)) { showError('Selecciona una imagen PNG o JPG.'); return; }
    }
    const body = new FormData();
    body.append('csrf_token', form.elements.csrf_token.value);
    if (useImage) body.append('imagen', getCaptureFile());
    else body.append('texto', text.value);
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 150000);
    setBusy(true);
    let nextResult = null;
    let nextError = null;
    try {
      const response = await fetch('/api/analizar', { method: 'POST', body, credentials: 'same-origin', signal: controller.signal, headers: { 'Accept': 'application/json' } });
      const data = await response.json().catch(() => null);
      if (response.ok && validResult(data)) nextResult = data;
      else if (!response.ok && validResult(data) && data.estado_analisis === 'fallo_tecnico') nextResult = data;
      else nextError = data && typeof data.causa === 'string' ? data.causa : data && typeof data.error === 'string' ? data.error : 'No se pudo obtener una respuesta válida. Puedes reintentar.';
    } catch (error) {
      nextResult = { estado_analisis: 'fallo_tecnico', nivel_riesgo: 'indeterminado', causa: error.name === 'AbortError' ? 'La solicitud superó el tiempo de espera. No se pudo completar el análisis. Puedes reintentar.' : 'No se pudo conectar con la aplicación. Comprueba que siga ejecutándose e intenta de nuevo.', hallazgos: [], recomendaciones: ['Puedes reintentar cuando la aplicación y la conexión estén disponibles.'], advertencia: 'No se obtuvo una evaluación del mensaje. No interpretes este fallo como riesgo bajo.', origen: useImage ? 'imagen' : 'texto' };
    } finally {
      clearTimeout(timeout);
      setBusy(false);
    }
    if (nextResult) renderResult(nextResult);
    else { setView('entry'); showError(nextError); }
  });
  document.getElementById('reset-button').addEventListener('click', () => {
    if (inFlight) return;
    form.reset();
    discardCapture();
    document.getElementById('character-count').textContent = '0 / 6.000';
    document.getElementById('file-description').textContent = '';
    updateMode();
    text.focus();
  });
  document.getElementById('clear-button').addEventListener('click', () => {
    if (inFlight) return;
    showCaptureNotice();
    text.value = '';
    discardCapture();
    document.getElementById('character-count').textContent = '0 / 6.000';
    document.getElementById('file-description').textContent = '';
    clearPreview();
    clearError();
    clearResult();
    (form.elements.modo.value === 'imagen' ? image : text).focus();
  });
  document.getElementById('image-remove').addEventListener('click', () => {
    if (inFlight) return;
    discardCapture();
    document.getElementById('file-description').textContent = '';
    clearPreview();
    clearError();
    clearResult();
    image.focus();
  });
  document.getElementById('edit-button').addEventListener('click', () => {
    if (inFlight) return;
    clearResult();
    (form.elements.modo.value === 'imagen' ? document.getElementById('image-change') : text).focus();
  });
  window.addEventListener('pagehide', clearPreview);
  fetch('/api/estado', { credentials: 'same-origin', headers: { 'Accept': 'application/json' } })
    .then(response => { if (!response.ok) throw new Error('status'); return response.json(); })
    .then(data => {
      document.getElementById('service-message').textContent = data.gemini_configurada ? 'Puedes enviar texto o imágenes. La disponibilidad de Gemini se comprueba al analizar tu mensaje.' : 'El servicio de análisis aún no está disponible. Inténtalo más tarde.';
    })
    .catch(() => { document.getElementById('service-message').textContent = 'No pudimos comprobar la disponibilidad del análisis. Revisa tu conexión e inténtalo de nuevo.'; });
})();
