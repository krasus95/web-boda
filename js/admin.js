{
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)], demo = !BODA.api;
  // Las respuestas las escriben los invitados: siempre como texto, nunca como HTML
  const el = (tag, props = {}, ...h) => { const e = Object.assign(document.createElement(tag), props); e.append(...h.filter(x => x != null && x !== '')); return e; };
  const chip = (c, t) => el('span', { className: c, textContent: t });
  const norma = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9 ]/g, ' ').split(/\s+/).filter(Boolean);
  const cuando = f => { const d = new Date(f); return isNaN(d) ? f : d.toLocaleString('es-ES', { dateStyle: 'medium', timeStyle: 'short' }); };
  let clave = '', resp = [], lista = [], tab = 'personas';

  const ejemplo = () => {
    const p = (nombre, tipo = 'Adulto', menu = 'Normal', alergias = '') => ({ nombre, tipo, menu, alergias });
    const g = (n, asiste, personas, ida, vuelta, alojamiento = '', cancion = '', mensaje = '') => ({ id: 'ej' + n, fecha: `2027-06-${10 + n}T18:2${n}:00Z`, titular: personas[0].nombre, telefono: '+34 600 000 00' + n, email: '', asiste, personas, ida, vuelta, alojamiento, cancion, mensaje });
    const r = [
      g(1, true, [p('Lucía Ejemplo'), p('Pablo Ejemplo', 'Adulto', 'Normal', 'Marisco')], true, true, 'Eurostars Gran Vía', 'Paquito el chocolatero', '¡Qué ganas!'),
      g(2, true, [p('Carmen Muestra', 'Adulto', 'Vegetariano')], true, false),
      g(3, true, [p('Javier Prueba'), p('Elena Prueba', 'Adulto', 'Normal', 'Gluten, Lactosa'), p('Leo Prueba', 'Niño o niña', 'Infantil'), p('Mar Prueba', 'Bebé', 'Infantil')], false, false, '', '', 'Necesitaremos una trona.'),
      g(4, false, [p('Ignacio Muestra', 'Adulto', '')], false, false, '', '', 'Ese fin de semana estamos fuera. ¡Un abrazo enorme!'),
      g(5, true, [p('Rosa Ejemplo', 'Adulto', 'Normal', 'Frutos secos, kiwi'), p('Manuel Ejemplo')], true, true, 'La Perla Granada Suites')];
    try { const mia = JSON.parse(localStorage.getItem('boda-am-prueba')); if (mia) r.push(mia); } catch { /* nada */ }
    return { respuestas: r, lista: ['Lucía Ejemplo', 'Carmen Muestra', 'Javier Prueba', 'Teresa Pendiente', 'Andrés Pendiente'] };
  };
  const pide = async (accion, extra = {}) => {
    if (demo) {
      if (accion === 'listar') return ejemplo();
      return { respuestas: accion === 'borrar' ? resp.filter(r => r.id !== extra.id) : resp, lista: extra.nombres || lista };
    }
    const r = await fetch(BODA.api, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ accion, clave, ...extra }) });
    const j = await r.json(); if (!j.ok) throw new Error(j.error); return j;
  };
  const haz = async (accion, extra) => {
    $('#fallo').hidden = true;
    try { ({ respuestas: resp, lista } = await pide(accion, extra)); resp.sort((a, b) => a.fecha < b.fecha ? 1 : -1); pinta(); return true; }
    catch (e) { if (e.message === 'clave') { salir('Contraseña incorrecta.'); return; } $('#fallo').textContent = 'No se ha podido conectar con la hoja de Google. Inténtalo de nuevo.'; $('#fallo').hidden = false; }
  };
  const gente = () => resp.flatMap(r => r.personas.map((p, i) => ({ ...p, r, primero: !i })));
  const pasa = (x, f) => !f || (f === 'si' ? x.r.asiste : f === 'no' ? !x.r.asiste : x.r.asiste && (f === 'alergia' ? !!x.alergias : f === 'ida' ? x.r.ida : f === 'vuelta' ? x.r.vuelta : x.tipo !== 'Adulto'));
  const barras = (caja, pares, vacio) => {
    const m = Math.max(...pares.map(x => x[1]), 1);
    caja.replaceChildren(...(pares.length ? pares.map(([k, n]) => { const i = el('i'); i.style.width = 100 * n / m + '%'; return el('div', { className: 'barra' }, el('span', { textContent: k }), i, el('b', { textContent: n })); }) : [el('p', { textContent: vacio })]));
  };
  const cuenta = xs => Object.entries(xs.reduce((o, x) => (o[x] = (o[x] || 0) + 1, o), {})).sort((a, b) => b[1] - a[1]);
  // Un nombre de la lista ha respondido si todas sus palabras están en el de alguna persona
  const pendientes = () => { const n = gente().map(p => new Set(norma(p.nombre))); return lista.filter(l => { const w = norma(l); return !n.some(s => w.every(x => s.has(x))); }); };

  const borrar = r => {
    const b = el('button', { className: 'quitar', textContent: 'Eliminar respuesta' });
    b.onclick = () => { if (b.dataset.ok) { b.disabled = true; haz('borrar', { id: r.id }); } else { b.dataset.ok = 1; b.textContent = 'Pulsa otra vez para eliminarla'; setTimeout(() => { delete b.dataset.ok; b.textContent = 'Eliminar respuesta'; }, 4000); } };
    return b;
  };
  const pinta = () => {
    const g = gente(), si = g.filter(p => p.r.asiste), f = $('#filtro').value, q = norma($('#buscar').value);
    const cifras = [['Vienen', si.length, 'si'], ['No vienen', g.length - si.length, 'no'], ['Adultos', si.filter(p => p.tipo === 'Adulto').length, 'si'], ['Niños y bebés', si.filter(p => p.tipo !== 'Adulto').length, 'ninos'],
      ['Autobús de ida', si.filter(p => p.r.ida).length, 'ida'], ['Autobús de vuelta', si.filter(p => p.r.vuelta).length, 'vuelta'], ['Con alergias', si.filter(p => p.alergias).length, 'alergia']];
    $('#cifras').replaceChildren(...cifras.map(([t, n, k], i) => el('button', { className: i ? '' : 'pral', onclick() { $('#filtro').value = k; tab = 'personas'; pinta(); } }, el('b', { textContent: n }), t)));
    barras($('#menus'), cuenta(si.map(p => p.menu)), 'Todavía no hay respuestas.');
    barras($('#alergias'), cuenta(si.flatMap(p => p.alergias.split(',').map(s => s.trim()).filter(Boolean).map(s => s[0].toUpperCase() + s.slice(1)))), 'Nadie ha indicado alergias.');
    $$('.tabs button').forEach(b => b.classList.toggle('on', b.dataset.t === tab));
    $('#filtros').hidden = tab === 'pendientes';
    const ve = g.filter(x => pasa(x, f) && q.every(w => norma(x.nombre + ' ' + x.r.titular).some(n => n.startsWith(w))));
    const v = $('#vista');
    if (tab === 'personas') {
      $('#num').textContent = `${ve.length} ${ve.length === 1 ? 'persona' : 'personas'}`;
      const cab = ['Nombre', 'Asiste', 'Tipo', 'Menú', 'Alergias', 'Bus ida', 'Bus vuelta', 'Responde', 'Teléfono'];
      v.replaceChildren(el('table', {}, el('thead', {}, el('tr', {}, ...cab.map(c => el('th', { textContent: c })))), el('tbody', {}, ...ve.map(p => {
        const s = p.r.asiste, c = [p.nombre, chip(s ? 'si' : 'no', s ? 'Viene' : 'No viene'), s ? p.tipo : '', p.menu, s && p.alergias ? chip('al', p.alergias) : '', s ? (p.r.ida ? 'Sí' : 'No') : '', s ? (p.r.vuelta ? 'Sí' : 'No') : '', p.primero ? '' : p.r.titular, p.primero ? p.r.telefono : ''];
        return el('tr', {}, ...c.map((x, i) => { const td = el('td', {}, x); td.dataset.l = cab[i]; return td; }));
      }))));
    } else if (tab === 'respuestas') {
      const rs = resp.filter(r => ve.some(x => x.r === r)); $('#num').textContent = `${rs.length} ${rs.length === 1 ? 'respuesta' : 'respuestas'}`;
      v.replaceChildren(...rs.map(r => el('article', { className: 'resp' },
        el('h3', {}, r.titular, chip(r.asiste ? 'si' : 'no', r.asiste ? `Vienen ${r.personas.length}`.replace('Vienen 1', r.personas.length === 1 ? 'Viene 1' : 'Vienen 1') : 'No viene')),
        r.personas.length > 1 ? el('p', { textContent: 'Con ' + r.personas.slice(1).map(p => p.nombre).join(', ') }) : '',
        el('p', { textContent: [r.telefono, r.email, r.alojamiento && 'Se aloja en: ' + r.alojamiento, r.cancion && 'Canción: ' + r.cancion].filter(Boolean).join(' · ') }),
        r.mensaje ? el('blockquote', { textContent: r.mensaje }) : '', el('small', { textContent: 'Recibida el ' + cuando(r.fecha) + '. ' }), borrar(r))));
    } else {
      const pe = pendientes(), t = el('textarea', { id: 'lista', rows: 12, value: lista.join('\n') });
      v.replaceChildren(el('div', { className: 'pend' },
        el('div', {}, el('h2', { textContent: lista.length ? `Faltan por responder ${pe.length} de ${lista.length}` : 'Añade tu lista de invitados' }), el('p', { textContent: lista.length ? 'La comparación es por nombre: si alguien ha escrito el suyo de otra forma, puede salir aquí por error.' : 'Pega los nombres y aquí verás quién no ha contestado todavía.' }), el('ul', {}, ...pe.map(n => el('li', { textContent: n })))),
        el('div', {}, el('label', { htmlFor: 'lista', textContent: 'Lista de invitados, un nombre por línea' }), t, el('p', { className: 'acciones' }, el('button', { className: 'boton', textContent: 'Guardar lista', onclick(e) { e.target.disabled = true; haz('lista', { nombres: t.value.split('\n').map(s => s.trim()).filter(Boolean) }).then(() => e.target.disabled = false); } })))));
    }
  };
  $$('.tabs button').forEach(b => b.onclick = () => { tab = b.dataset.t; pinta(); });
  $('#buscar').oninput = $('#filtro').onchange = pinta;
  $('#refrescar').onclick = async e => { e.target.disabled = true; await haz('listar'); e.target.disabled = false; };

  const carga = src => window.ExcelJS ? Promise.resolve() : new Promise((ok, mal) => document.head.append(el('script', { src, onload: ok, onerror: mal })));
  $('#excel').onclick = async e => {
    e.target.disabled = true;
    try {
      await carga('js/exceljs.min.js');
      const wb = new ExcelJS.Workbook(), g = gente(), si = g.filter(p => p.r.asiste), color = c => ({ type: 'pattern', pattern: 'solid', fgColor: { argb: 'FF' + c } });
      const hoja = (n, cols, filas) => {
        const h = wb.addWorksheet(n, { views: [{ state: 'frozen', ySplit: 1 }] });
        h.columns = cols.map(([header, width]) => ({ header, width })); h.addRows(filas);
        h.getRow(1).eachCell(c => { c.fill = color('6D1029'); c.font = { bold: true, color: { argb: 'FFFFFFFF' } }; });
        h.eachRow(r => { r.alignment = { vertical: 'top', wrapText: true }; });
        if (filas.length) h.autoFilter = { from: { row: 1, column: 1 }, to: { row: filas.length + 1, column: cols.length } };
        return h;
      };
      const sn = v => v ? 'Sí' : 'No';
      const h = hoja('Personas', [['Nombre', 28], ['Asiste', 10], ['Tipo', 14], ['Menú', 14], ['Alergias', 32], ['Bus ida', 10], ['Bus vuelta', 11], ['Responde', 28], ['Teléfono', 18], ['Correo', 28], ['Alojamiento', 26], ['Canción', 28], ['Mensaje', 50], ['Fecha', 20]],
        g.map(p => [p.nombre, sn(p.r.asiste), p.tipo, p.menu, p.r.asiste ? p.alergias : '', p.r.asiste ? sn(p.r.ida) : '', p.r.asiste ? sn(p.r.vuelta) : '', p.r.titular, p.r.telefono, p.r.email, ...(p.primero ? [p.r.alojamiento, p.r.cancion, p.r.mensaje] : ['', '', '']), cuando(p.r.fecha)]));
      g.forEach((p, i) => { const r = h.getRow(i + 2); r.getCell(2).fill = color(p.r.asiste ? 'DFE5C4' : 'E7DDE1'); if (p.r.asiste && p.alergias) r.getCell(5).fill = color('F6CFC8'); if (p.r.ida && p.r.asiste) r.getCell(6).fill = color('F6DFAE'); if (p.r.vuelta && p.r.asiste) r.getCell(7).fill = color('F6DFAE'); });
      hoja('Resumen', [['Concepto', 30], ['Personas', 12]], [['Vienen', si.length], ['No vienen', g.length - si.length], ['Niños y bebés', si.filter(p => p.tipo !== 'Adulto').length], ['Autobús de ida', si.filter(p => p.r.ida).length], ['Autobús de vuelta', si.filter(p => p.r.vuelta).length], ['Con alergias', si.filter(p => p.alergias).length], ...cuenta(si.map(p => p.menu)).map(([k, n]) => ['Menú ' + k.toLowerCase(), n])]);
      if (lista.length) hoja('Sin responder', [['Nombre', 34]], pendientes().map(n => [n]));
      const u = URL.createObjectURL(new Blob([await wb.xlsx.writeBuffer()])); el('a', { href: u, download: 'invitados-boda.xlsx' }).click(); setTimeout(() => URL.revokeObjectURL(u), 5000);
    } catch { $('#fallo').textContent = 'No se ha podido crear el Excel. Inténtalo de nuevo.'; $('#fallo').hidden = false; }
    e.target.disabled = false;
  };

  const salir = aviso => { sessionStorage.removeItem('boda-clave'); clave = ''; resp = []; $('#panel').hidden = true; $('#entrar').hidden = false; $('#malo').textContent = aviso || ''; $('#malo').hidden = !aviso; $('#clave').value = ''; $('#clave').focus(); };
  const abre = async () => { $('#entrar').hidden = true; $('#panel').hidden = false; if (await haz('listar') && !demo) sessionStorage.setItem('boda-clave', clave); };
  $('#entrar').onsubmit = e => { e.preventDefault(); clave = $('#clave').value.trim(); abre(); };
  $('#salir').onclick = () => salir(); $('#salir').hidden = demo;
  $('.demo').hidden = !demo;
  clave = sessionStorage.getItem('boda-clave') || '';
  if (demo || clave) abre(); else salir();
}
