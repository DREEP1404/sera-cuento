(() => {
  'use strict';
  const form = document.getElementById('recovery-form');
  if (!form) return;
  const options = document.getElementById('recovery-options');
  const submit = document.getElementById('recovery-submit');
  const loading = document.getElementById('recovery-loading');
  const result = document.getElementById('recovery-result');
  const error = document.getElementById('recovery-error');
  const checkboxes = [...form.querySelectorAll('input[name="situaciones"]')];
  const labels = new Map(checkboxes.map(input => [input.value, input.nextElementSibling.textContent]));
  const officialHosts = new Set(['www.bgeneral.com', 'consumer.ftc.gov', 'support.google.com']);
  const failureMessage = 'No pudimos consultar la orientación. Tus opciones se conservan; puedes volver a intentarlo.';
  let controller = null;

  function showView(view) {
    form.hidden = view !== 'selection';
    loading.hidden = view !== 'loading';
    result.hidden = view !== 'result';
    options.disabled = view === 'loading';
    submit.disabled = view === 'loading';
    form.setAttribute('aria-busy', String(view === 'loading'));
  }

  function showError(message) {
    showView('selection');
    error.textContent = message;
    error.hidden = false;
    error.focus();
  }

  function isText(value, max) {
    return typeof value === 'string' && value.trim().length > 0 && value.length <= max;
  }

  function isId(value) {
    return typeof value === 'string' && /^[a-z0-9_-]{1,64}$/.test(value);
  }

  function officialUrl(value) {
    if (!isText(value, 2048)) return null;
    try {
      const url = new URL(value);
      return url.protocol === 'https:' && officialHosts.has(url.hostname) && !url.username && !url.password && !url.port ? url.href : null;
    } catch {
      return null;
    }
  }

  function validDate(value) {
    if (typeof value !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
    const date = new Date(`${value}T00:00:00Z`);
    return !Number.isNaN(date.getTime()) && date.toISOString().slice(0, 10) === value;
  }

  function validateSources(sources) {
    if (!Array.isArray(sources) || sources.length < 1 || sources.length > 16) throw new Error('Invalid sources');
    const unique = new Map();
    for (const source of sources) {
      if (!source || !isId(source.id) || unique.has(source.id) || !isText(source.titulo, 240) || !officialUrl(source.url) || !validDate(source.revisado_en)) throw new Error('Invalid source');
      unique.set(source.id, source);
    }
    return unique;
  }

  function validateSteps(steps, sources) {
    if (!Array.isArray(steps) || steps.length < 1 || steps.length > 32) throw new Error('Invalid steps');
    const unique = new Set();
    for (const step of steps) {
      if (!step || !isId(step.id) || unique.has(step.id) || !isText(step.titulo, 160) || !isText(step.descripcion, 2400) || !Number.isInteger(step.prioridad) || step.prioridad < 0 || step.prioridad > 1000) throw new Error('Invalid step');
      if (!Array.isArray(step.fuentes) || step.fuentes.length < 1 || step.fuentes.length > sources.size || new Set(step.fuentes).size !== step.fuentes.length || step.fuentes.some(id => !sources.has(id))) throw new Error('Invalid references');
      unique.add(step.id);
    }
  }

  function validateResponse(data, selected) {
    if (data?.estado !== 'orientacion' || data.version !== '2026-12-12.1' || !isText(data.advertencia, 1600)) throw new Error('Invalid response');
    if (!Array.isArray(data.situaciones) || data.situaciones.length !== selected.length || new Set(data.situaciones).size !== selected.length || data.situaciones.some(id => !selected.includes(id))) throw new Error('Invalid selection');
    const sources = validateSources(data.fuentes);
    validateSteps(data.pasos, sources);
    return sources;
  }

  function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  function renderPlan(data, sources) {
    document.getElementById('recovery-selected').textContent = `Situaciones elegidas: ${data.situaciones.map(id => labels.get(id)).join('; ')}.`;
    const steps = document.getElementById('recovery-steps');
    steps.replaceChildren();
    for (const step of [...data.pasos].sort((a, b) => a.prioridad - b.prioridad)) {
      const item = element('li');
      item.append(element('h3', step.titulo), element('p', step.descripcion));
      item.append(element('p', `Fuentes: ${step.fuentes.map(id => sources.get(id).titulo).join('; ')}.`, 'recovery-step-sources'));
      steps.append(item);
    }
    const sourceList = document.getElementById('recovery-sources');
    sourceList.replaceChildren();
    const dateFormat = new Intl.DateTimeFormat('es-PA', { dateStyle: 'long', timeZone: 'UTC' });
    for (const source of sources.values()) {
      const item = element('li');
      const link = element('a', source.titulo);
      link.href = officialUrl(source.url);
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      const reviewDate = dateFormat.format(new Date(`${source.revisado_en}T00:00:00Z`));
      item.append(link, element('small', `Revisado el ${reviewDate}. Abre una fuente externa.`));
      sourceList.append(item);
    }
    document.querySelector('.recovery-sources').open = false;
    document.getElementById('recovery-warning').textContent = data.advertencia;
    showView('result');
    document.getElementById('recovery-result-title').focus();
  }

  async function requestPlan(selected) {
    const body = new FormData();
    body.set('csrf_token', form.elements.csrf_token.value);
    selected.forEach(value => body.append('situaciones', value));
    controller = new AbortController();
    const timeout = window.setTimeout(() => controller?.abort(), 25000);
    try {
      const response = await fetch(form.action, { method: 'POST', body, signal: controller.signal, credentials: 'same-origin', headers: { Accept: 'application/json' } });
      const data = await response.json();
      if (!response.ok) {
        showError([403, 422, 429, 503].includes(response.status) && isText(data.mensaje, 600) ? data.mensaje : failureMessage);
        return;
      }
      renderPlan(data, validateResponse(data, selected));
    } catch {
      showError(failureMessage);
    } finally {
      window.clearTimeout(timeout);
      controller = null;
    }
  }

  form.addEventListener('submit', event => {
    event.preventDefault();
    if (controller) return;
    const selected = checkboxes.filter(input => input.checked).map(input => input.value);
    if (!selected.length) {
      options.setAttribute('aria-invalid', 'true');
      showError('Elige al menos una situación para consultar los pasos. Puedes marcar varias.');
      return;
    }
    error.hidden = true;
    options.removeAttribute('aria-invalid');
    showView('loading');
    void requestPlan(selected);
  });

  form.addEventListener('change', () => {
    error.hidden = true;
    options.removeAttribute('aria-invalid');
  });
  document.getElementById('recovery-back').addEventListener('click', () => {
    showView('selection');
    error.hidden = true;
    checkboxes[0].focus();
  });
  window.addEventListener('pagehide', () => {
    controller?.abort();
    showView('selection');
  });
})();
