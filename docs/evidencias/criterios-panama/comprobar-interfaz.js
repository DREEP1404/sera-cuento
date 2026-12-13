globalThis.comprobarInterfaz = async (page) => {
  const failures = [];
  const errors = [];
  const requests = [];
  const checks = [];
  let result;
  const base = { estado_analisis: 'evaluado', nivel_riesgo: 'bajo', causa: '', explicacion: 'No encontramos solicitudes o señales preocupantes en el mensaje.', hallazgos: [], recomendaciones: [], advertencia: 'Bajo no significa seguro.', origen: 'texto', enlaces_detectados: [] };
  const scenarios = [
    { name: 'texto-sin-enlace', urls: [], origin: 'texto' },
    { name: 'texto-enlace', urls: ['https://example.com/'], origin: 'texto' },
    { name: 'siguiente-sin-enlace', urls: [], origin: 'texto' },
    { name: 'imagen-sin-enlace', urls: [], origin: 'imagen' },
    { name: 'imagen-con-enlace', urls: ['https://example.com/'], origin: 'imagen' },
    { name: 'fallo-sin-enlace', urls: [], origin: 'texto', technical: true },
  ];
  // Operations mutate the same browser; preserve order instead of Promise.all.
  async function prepareInput(spec) {
    if (spec.origin === 'imagen') {
      await page.locator('input[name=modo][value=imagen]').check();
      await page.locator('#imagen').setInputFiles({name: 'sintetica.png', mimeType: 'image/png', buffer: Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+j90kAAAAASUVORK5CYII=', 'base64')});
      return;
    }
    await page.locator('input[name=modo][value=texto]').check();
    await page.locator('#texto').fill(spec.urls.length ? 'La lectura está en https://example.com/' : 'Hola hermano, ¿cómo estás?');
  }
  async function checkHiddenFocus(width, spec) {
    await page.locator('#result-heading').focus();
    await Array.from({length: 14}).reduce(previous => previous.then(async () => {
      await page.keyboard.press('Tab');
      const isInside = await page.evaluate(() => Boolean(document.activeElement.closest('#link-review-section')));
      if (isInside) failures.push({width, name: spec.name, hiddenControlFocused: true});
    }), Promise.resolve());
  }
  async function checkVisibleAddress(width, spec) {
    const address = await page.locator('#link-address').inputValue();
    if (address !== spec.urls[0]) failures.push({width, name: spec.name, wrongAddress: true});
    await page.locator('#link-address').fill('https://example.org/original');
    const viewerVisible = await page.locator('#link-enlarge').isVisible();
    if (viewerVisible !== (spec.origin === 'imagen')) failures.push({width, name: spec.name, wrongViewer: true});
  }
  async function captureCase(width, spec) {
    if (width !== 390 || !['texto-sin-enlace', 'imagen-con-enlace'].includes(spec.name)) return;
    await page.screenshot({path: `C:/Users/Libre/OneDrive/Documentos/SeráCuento-APP/sera-cuento/docs/evidencias/criterios-panama/${spec.name}.png`, fullPage: true});
  }
  async function verifyCase(width, spec) {
    result = { ...base, origen: spec.origin, enlaces_detectados: spec.urls };
    if (spec.technical) Object.assign(result, {estado_analisis: 'fallo_tecnico', nivel_riesgo: 'indeterminado', causa: 'No pudimos completar el análisis. Inténtalo de nuevo.'});
    await prepareInput(spec);
    await page.locator('#submit-button').click();
    await page.locator('#result-heading').waitFor({state: 'visible'});
    const visible = await page.locator('#link-review-section').isVisible();
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    if (visible !== Boolean(spec.urls.length) || overflow) failures.push({width, name: spec.name, visible, overflow});
    if (spec.urls.length) await checkVisibleAddress(width, spec);
    else await checkHiddenFocus(width, spec);
    checks.push({width, caso: spec.name, panel_visible: visible, overflow});
    await captureCase(width, spec);
    await page.locator('#reset-button').click();
    if (await page.locator('#link-review-section').isVisible()) failures.push({width, resetVisible: true});
  }
  page.on('pageerror', e => errors.push(e.message));
  await page.route('**/api/analizar', route => route.fulfill({json: result}));
  await page.route('**/api/revisar-enlace', route => {
    requests.push('reputation');
    return route.fulfill({json: {}});
  });
  async function verifyWidth(width) {
    await page.setViewportSize({width, height: 1000});
    await page.goto('http://127.0.0.1:8080/');
    await scenarios.reduce((previous, spec) => previous.then(() => verifyCase(width, spec)), Promise.resolve());
  }
  await [320, 390, 1440].reduce((previous, width) => previous.then(() => verifyWidth(width)), Promise.resolve());
  if (errors.length || failures.length || requests.length) throw new Error(JSON.stringify({errors, failures, requests}));
  return {checks, errors, failures, consultas_externas_por_la_prueba: requests.length, backend_analisis: 'simulado exclusivamente para comprobar interfaz'};
}
