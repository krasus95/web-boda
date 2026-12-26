{
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const C = window.BODA;

  // Enlaces a Google Maps
  for (const a of $$('[data-mapa]')) {
    a.href = 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(a.dataset.mapa);
    a.target = '_blank'; a.rel = 'noopener';
  }

  // Cuenta atrás hasta la ceremonia: 13:15 en Granada (UTC+2 en esa fecha)
  let reloj;
  const cuenta = () => {
    clearTimeout(reloj);
    const m = Math.ceil((Date.UTC(2027, 9, 23, 11, 15) - Date.now()) / 6e4);
    if (m <= 0) { $('#cuenta').replaceChildren(Object.assign(document.createElement('p'), { textContent: m > -1440 ? '¡Ha llegado el gran día!' : '¡Gracias por acompañarnos!' })); return; }
    for (const [id, n, uno] of [['c-dias', Math.floor(m / 1440), 'día'], ['c-horas', Math.floor(m / 60) % 24, 'hora'], ['c-min', m % 60, 'minuto']]) {
      const b = document.getElementById(id); b.textContent = n; b.nextElementSibling.textContent = n === 1 ? uno : uno + 's';
    }
    reloj = setTimeout(cuenta, 60000 - Date.now() % 60000 + 50);
  };
  cuenta();
  document.addEventListener('visibilitychange', () => { if (!document.hidden && $('#c-dias')) cuenta(); });

  // Datos de config.js
  for (const p of $$('[data-tel]')) {
    const t = C[p.dataset.tel];
    if (!t) { p.append('Teléfono próximamente'); continue; }
    const wa = document.createElement('a'), tel = document.createElement('a');
    tel.href = 'tel:' + t.replace(/[^\d+]/g, ''); tel.textContent = t;
    wa.href = 'https://wa.me/' + t.replace(/\D/g, ''); wa.textContent = 'WhatsApp'; wa.target = '_blank'; wa.rel = 'noopener';
    p.append(tel, wa);
  }
  if (C.fechaLimite) for (const p of $$('.limite')) { p.textContent = `Por favor, confirma antes del ${C.fechaLimite}.`; p.hidden = false; }
  if (C.iban) {
    $('#cuentaRegalo').hidden = false; $('#ibanPronto').hidden = true; $('.iban').textContent = C.iban;
    $('#copiar').onclick = async e => {
      try { await navigator.clipboard.writeText(C.iban.replace(/\s/g, '')); e.target.textContent = 'Copiado'; }
      catch { getSelection().selectAllChildren($('.iban')); }
    };
  }

  // El menú es transparente mientras está sobre la foto de portada
  const sobre = () => $('#barra').classList.toggle('sobre', !$('#web').hidden && !$('#menu').classList.contains('abierto') && scrollY < innerHeight * .6);
  addEventListener('scroll', sobre, { passive: true });

  // Menú del móvil
  const abrir = $('#abrir'), menu = $('#menu');
  const poner = v => { menu.classList.toggle('abierto', v); abrir.setAttribute('aria-expanded', v); sobre(); };
  abrir.onclick = () => poner(!menu.classList.contains('abierto'));
  addEventListener('keydown', e => { if (e.key === 'Escape') poner(false); });
  document.addEventListener('click', e => { if (e.target.closest('#menu a, .marca')) poner(false); });

  // La web y el formulario son dos vistas de la misma página: #confirmar abre el formulario
  const ver = () => {
    const id = location.hash.slice(1), f = id === 'confirmar';
    const cambia = $('#web').hidden !== f;
    $('#web').hidden = f; $('#confirmar').hidden = !f;
    if (f) scrollTo({ top: 0, behavior: 'instant' });
    else if (cambia) document.getElementById(id)?.scrollIntoView({ behavior: 'instant' });
  };
  addEventListener('hashchange', () => { ver(); sobre(); }); ver(); sobre();

  // Sección actual en el menú
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) $$('#menu a').forEach(a => a.classList.toggle('aqui', a.hash === '#' + e.target.id));
  }), { rootMargin: '-45% 0px -50%' });
  $$('main section').forEach(s => io.observe(s));
}
