async (page) => {
  const failures = [];
  const errors = [];
  const requests = [];
  page.on('pageerror', e => errors.push(e.message));
  let result;
  const base = { estado_analisis: 'evaluado', nivel_riesgo: 'bajo', causa: '', explicacion: 'No encontramos solicitudes o señales preocupantes en el mensaje.', hallazgos: [], recomendaciones: [], advertencia: 'Bajo no significa seguro.', origen: 'texto', enlaces_detectados: [] };
  await page.route('**/api/analizar', route => route.fulfill({json: result}));
  await page.route('**/api/revisar-enlace', route => { requests.push('reputation'); return route.fulfill({json: {}}); });
  const checks = [];
  for (const width of [320, 390, 1440]) {
    await page.setViewportSize({width, height: 1000});
    await page.goto('http://127.0.0.1:8080/');
    for (const spec of [
      { name: 'texto-sin-enlace', urls: [], origin: 'texto' },
      { name: 'texto-enlace', urls: ['https://example.com/'], origin: 'texto' },
      { name: 'siguiente-sin-enlace', urls: [], origin: 'texto' },
      { name: 'imagen-sin-enlace', urls: [], origin: 'imagen' },
      { name: 'imagen-con-enlace', urls: ['https://example.com/'], origin: 'imagen' },
      { name: 'fallo-sin-enlace', urls: [], origin: 'texto', technical: true },
    ]) {
      result = { ...base, origen: spec.origin, enlaces_detectados: spec.urls };
      if (spec.technical) Object.assign(result, {estado_analisis: 'fallo_tecnico', nivel_riesgo: 'indeterminado', causa: 'No pudimos completar el análisis. Inténtalo de nuevo.'});
      if (spec.origin === 'imagen') {
        await page.locator('input[name=modo][value=imagen]').check();
        // Blank synthetic PNG for interface only; never submitted to Gemini.
        await page.locator('#imagen').setInputFiles({name: 'sintetica.png', mimeType: 'image/png', buffer: Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+j90kAAAAASUVORK5CYII=', 'base64')});
      } else {
        await page.locator('input[name=modo][value=texto]').check();
        await page.locator('#texto').fill(spec.urls.length ? 'La lectura está en https://example.com/' : 'Hola hermano, ¿cómo estás?');
      }
      await page.locator('#submit-button').click();
      await page.locator('#result-heading').waitFor({state: 'visible'});
      const visible = await page.locator('#link-review-section').isVisible();
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
      if (visible !== Boolean(spec.urls.length) || overflow) failures.push({width, name: spec.name, visible, overflow});
      if (spec.urls.length) {
        if (await page.locator('#link-address').inputValue() !== spec.urls[0]) failures.push({width, name: spec.name, wrongAddress: true});
        await page.locator('#link-address').fill('https://example.org/original');
        if (await page.locator('#link-enlarge').isVisible() !== (spec.origin === 'imagen')) failures.push({width, name: spec.name, wrongViewer: true});
      } else {
        await page.locator('#result-heading').focus();
        for (let i = 0; i < 14; i++) {
          await page.keyboard.press('Tab');
          if (await page.evaluate(() => Boolean(document.activeElement.closest('#link-review-section')))) failures.push({width, name: spec.name, hiddenControlFocused: true});
        }
      }
      checks.push({width, caso: spec.name, panel_visible: visible, overflow});
      if (width === 390 && ['texto-sin-enlace', 'imagen-con-enlace'].includes(spec.name)) await page.screenshot({path: `C:/Users/Libre/OneDrive/Documentos/SeráCuento-APP/sera-cuento/docs/evidencias/criterios-panama/${spec.name}.png`, fullPage: true});
      await page.locator('#reset-button').click();
      if (await page.locator('#link-review-section').isVisible()) failures.push({width, resetVisible: true});
    }
  }
  if (errors.length || failures.length || requests.length) throw Error(JSON.stringify({errors, failures, requests}));
  return {checks, errors, failures, consultas_externas_por_la_prueba: requests.length, backend_analisis: 'simulado exclusivamente para comprobar interfaz'};
}
