{
  const $ = s => document.querySelector(s), form = $('#rsvp');
  const ALERGIAS = ['Gluten', 'Lactosa', 'Huevo', 'Frutos secos', 'Marisco', 'Pescado'];
  const MENUS = ['Normal', 'Vegetariano', 'Vegano', 'Infantil'];
  const TIPOS = ['Adulto', 'Niño o niña', 'Bebé'];
  const CLAVE = 'boda-am-respuesta', MAX = 10;
  const nueva = () => ({ nombre: '', tipo: 'Adulto', menu: 'Normal', alergias: [], otras: '' });
  const guardado = (() => { try { return JSON.parse(localStorage.getItem(CLAVE)); } catch { return null; } })();
  // El id permite corregir la respuesta desde el mismo dispositivo sin duplicarla
  let est = guardado || { id: crypto.randomUUID(), enviado: false, campos: {}, personas: [nueva()] };
  const memoriza = () => { try { localStorage.setItem(CLAVE, JSON.stringify(est)); } catch { /* sin almacenamiento */ } };

  const el = (tag, props = {}, ...hijos) => { const e = Object.assign(document.createElement(tag), props); e.append(...hijos); return e; };
  const elegir = (id, lista, valor, alCambiar) => {
    const s = el('select', { id }, ...lista.map(o => el('option', { value: o, textContent: o })));
    s.value = valor; s.onchange = () => { alCambiar(s.value); memoriza(); };
    return s;
  };
  const pinta = () => {
    $('#personas').replaceChildren(...est.personas.map((p, i) => {
      const caja = el('div', { className: 'persona' }), cab = el('header', {}, el('h3', { textContent: i ? `Acompañante ${i}` : 'Tú' }));
      if (i) cab.append(el('button', { type: 'button', textContent: 'Quitar', ariaLabel: `Quitar acompañante ${i}`, onclick() { est.personas.splice(i, 1); if (est.personas.length < 2) est.campos.compania = 'solo'; aplica(); memoriza(); } }));
      caja.append(cab);
      if (i) {
        const n = el('input', { id: `p${i}-nombre`, value: p.nombre, maxLength: 100, oninput() { p.nombre = n.value; memoriza(); } });
        caja.append(el('label', { htmlFor: n.id, textContent: 'Nombre y apellidos' }), n);
      }
      const par = el('div', { className: 'par' });
      if (i) par.append(el('div', {}, el('label', { htmlFor: `p${i}-tipo`, textContent: 'Edad' }), elegir(`p${i}-tipo`, TIPOS, p.tipo, v => p.tipo = v)));
      par.append(el('div', {}, el('label', { htmlFor: `p${i}-menu`, textContent: 'Menú' }), elegir(`p${i}-menu`, i ? MENUS : MENUS.slice(0, 3), p.menu, v => p.menu = v)));
      const al = el('div', { className: 'opciones alergias', role: 'group', ariaLabel: 'Alergias o intolerancias' }, ...ALERGIAS.map((a, k) => {
        const c = el('input', { type: 'checkbox', id: `p${i}-al${k}`, checked: p.alergias.includes(a), onchange() { p.alergias = ALERGIAS.filter(x => x === a ? c.checked : p.alergias.includes(x)); memoriza(); } });
        return el('label', {}, c, el('span', { textContent: a }));
      }));
      const o = el('input', { id: `p${i}-otras`, value: p.otras, maxLength: 200, oninput() { p.otras = o.value; memoriza(); } });
      caja.append(par, el('p', { className: 'pregunta', textContent: 'Alergias o intolerancias (marca las que haya)' }), al, el('label', { htmlFor: o.id, textContent: 'Otras alergias o detalles' }), o);
      return caja;
    }));
    const varios = est.campos.compania === 'acompanado';
    $('#anadir').hidden = !varios || est.personas.length >= MAX;
  };
  const aplica = () => {
    for (const i of ['nombre', 'telefono', 'email']) $('#' + i).value = est.campos[i] || '';
    for (const r of form.querySelectorAll('input[type=radio]')) r.checked = est.campos[r.name] === r.value;
    $('#siViene').hidden = est.campos.asiste !== 'si';
    $('#yaEnviado').hidden = !est.enviado;
    pinta();
  };
  form.addEventListener('input', e => {
    e.target.classList.remove('mal');
    if (e.target.type === 'radio') {
      est.campos[e.target.name] = e.target.value;
      if (e.target.name === 'compania') {
        if (e.target.value === 'solo') est.personas.length = 1; else if (est.personas.length < 2) est.personas.push(nueva());
        pinta();
      }
      $('#siViene').hidden = est.campos.asiste !== 'si';
    } else if (['nombre', 'telefono', 'email'].includes(e.target.id)) est.campos[e.target.id] = e.target.value;
    memoriza();
  });
  $('#anadir').onclick = () => { est.personas.push(nueva()); pinta(); memoriza(); $(`#p${est.personas.length - 1}-nombre`).focus(); };

  const norma = n => (n || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
  const incompleto = n => norma(n).length < 2;
  const lista = ns => ns.join(', ').replace(/, ([^,]*)$/, ' y $1');
  const revisa = () => {
    const c = est.campos, mal = (s, t) => ({ el: $(s), t });
    if (!c.nombre?.trim()) return mal('#nombre', 'Escribe tu nombre y apellidos.');
    if (incompleto(c.nombre)) return mal('#nombre', 'Escribe también tus apellidos, para no confundirte con otra persona.');
    if ((c.telefono || '').replace(/\D/g, '').length < 9) return mal('#telefono', 'Escribe un teléfono válido, por si necesitamos avisarte de algo.');
    if (c.email?.trim() && !/^\S+@\S+\.\S+$/.test(c.email.trim())) return mal('#email', 'Revisa el correo electrónico.');
    if (!c.asiste) return mal('#asiste-si', 'Dinos si podrás venir.');
    if (c.asiste === 'si') {
      if (!c.compania) return mal('#comp-solo', 'Dinos si vienes solo o con más gente.');
      const i = est.personas.findIndex((p, i) => i && !p.nombre.trim());
      if (i > 0) return mal(`#p${i}-nombre`, `Escribe el nombre del acompañante ${i}.`);
      const k = est.personas.findIndex((p, i) => i && incompleto(p.nombre));
      if (k > 0) return mal(`#p${k}-nombre`, `Escribe también los apellidos del acompañante ${k}.`);
      const nombres = est.personas.map((p, i) => norma(i ? p.nombre : c.nombre).join(' ')), d = nombres.findIndex((n, i) => nombres.indexOf(n) < i);
      if (d > 0) return mal(`#p${d}-nombre`, `${est.personas[d].nombre.trim()} está dos veces en este formulario. Si son dos personas que se llaman igual, añade algo que las distinga.`);
      if (!c.ida) return mal('#ida-si', 'Dinos si usaréis el autobús de ida.');
      if (!c.vuelta) return mal('#vuelta-si', 'Dinos si usaréis el autobús de vuelta.');
    }
  };
  const avisa = t => { $('#error').textContent = t || ''; $('#error').hidden = !t; };

  form.onsubmit = async e => {
    e.preventDefault(); avisa();
    const f = revisa();
    if (f) { avisa(f.t); f.el.classList.add('mal'); f.el.focus({ preventScroll: true }); (f.el.closest('label') || f.el).scrollIntoView({ block: 'center' }); return; }
    const c = est.campos, si = c.asiste === 'si', t = v => (v || '').trim();
    const personas = (si ? est.personas : est.personas.slice(0, 1)).map((p, i) => ({
      nombre: t(i ? p.nombre : c.nombre), tipo: p.tipo, menu: si ? p.menu : '',
      alergias: si ? [...p.alergias, t(p.otras)].filter(Boolean).join(', ') : '',
    }));
    const datos = { id: est.id, titular: t(c.nombre), telefono: t(c.telefono), email: t(c.email), asiste: si, personas,
      ida: si && c.ida === 'si', vuelta: si && c.vuelta === 'si' };
    const b = $('#enviar'); b.disabled = true; b.textContent = 'Enviando…';
    try {
      if (BODA.api) {
        // text/plain evita la comprobación previa de CORS, que Apps Script no admite
        const r = await fetch(BODA.api, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ accion: 'guardar', web2: $('#web2').value, datos }) });
        const j = await r.json();
        if (j.error === 'duplicado') {
          const yo = j.nombres.includes(personas[0].nombre), i = personas.findIndex(p => j.nombres.includes(p.nombre)), campo = $(i ? `#p${i}-nombre` : '#nombre');
          avisa(`${lista(j.nombres)} ya ${j.nombres.length > 1 ? 'constan' : 'consta'} en otra respuesta, así que no hemos guardado esta para no duplicar. `
            + (yo ? 'Si quieres cambiar algo, hazlo desde el móvil u ordenador con el que se respondió' : 'Pulsa «Quitar» en quien esté repetido y vuelve a enviarla')
            + `. Si crees que es un error, escríbenos: Alberto, ${BODA.telefonoAlberto}; María, ${BODA.telefonoMaria}.`);
          campo.classList.add('mal'); return;
        }
        if (!j.ok) throw new Error(j.error);
      } else try { localStorage.setItem('boda-am-prueba', JSON.stringify({ ...datos, fecha: new Date().toISOString() })); } catch { /* sin almacenamiento */ }
      est.enviado = true; memoriza();
      $('#gracias h1').textContent = si ? '¡Gracias, nos vemos en Granada!' : 'Gracias por avisarnos';
      $('#gracias .grande').textContent = si ? `Hemos apuntado a ${lista(personas.map(p => p.nombre))}.` : 'Te echaremos mucho de menos ese día.';
      $('#prueba').hidden = !!BODA.api;
      $('#prueba').textContent = 'La web está en pruebas: esta respuesta no se ha enviado a nadie.';
      form.hidden = true; $('#gracias').hidden = false; $('#gracias').focus({ preventScroll: true }); scrollTo({ top: 0, behavior: 'instant' });
    } catch {
      avisa('No hemos podido guardar tu respuesta. Comprueba la conexión e inténtalo de nuevo; lo que has escrito sigue aquí. Si vuelve a fallar, escríbenos por teléfono.');
    } finally { b.disabled = false; b.textContent = 'Enviar respuesta'; }
  };
  const vuelve = () => { form.hidden = false; $('#gracias').hidden = true; aplica(); };
  $('#cambiar').onclick = () => { vuelve(); scrollTo({ top: 0, behavior: 'instant' }); };
  addEventListener('hashchange', () => { if (location.hash === '#confirmar' && !$('#gracias').hidden) vuelve(); });
  aplica();
}
