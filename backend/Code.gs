/**
 * Backend de la web de boda. Vive dentro de una hoja de cálculo de Google
 * (Extensiones > Apps Script). Pasos de instalación en README.md.
 */
const HOJA = 'Respuestas';
const HOJA_LISTA = 'Lista de invitados';
const COLUMNAS = ['ID', 'Fecha', 'Responde', 'Teléfono', 'Correo', 'Asiste', 'Nombre', 'Tipo', 'Menú', 'Alergias',
  'Bus ida', 'Bus vuelta', 'Alojamiento', 'Canción', 'Mensaje'];

/** Ejecutar UNA vez desde el editor. Crea las hojas y la contraseña del panel. */
function configurar() {
  hoja_(HOJA); hoja_(HOJA_LISTA);
  const props = PropertiesService.getScriptProperties();
  if (!props.getProperty('CLAVE_ADMIN')) props.setProperty('CLAVE_ADMIN', Utilities.getUuid().replace(/-/g, '').slice(0, 14));
  console.log('Contraseña del panel: ' + props.getProperty('CLAVE_ADMIN'));
}

function doGet() { return json_({ ok: true }); }

function doPost(e) {
  try {
    const p = JSON.parse(e.postData.contents);
    if (p.accion === 'guardar') {
      if (!p.web2) guardar_(limpiar_(p.datos)); // web2 es un campo trampa para robots
      return json_({ ok: true });
    }
    if (!claveCorrecta_(p.clave)) return json_({ ok: false, error: 'clave' });
    if (p.accion === 'borrar') conBloqueo_(() => quitar_(String(p.id)));
    else if (p.accion === 'lista') guardarLista_(p.nombres);
    else if (p.accion !== 'listar') return json_({ ok: false, error: 'accion' });
    return json_({ ok: true, respuestas: leer_(), lista: leerLista_() });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, error: 'interno' });
  }
}

function claveCorrecta_(clave) {
  const buena = PropertiesService.getScriptProperties().getProperty('CLAVE_ADMIN');
  if (buena && String(clave) === buena) return true;
  Utilities.sleep(1000); // frena los intentos a ciegas
  return false;
}

function limpiar_(d) {
  const t = (v, n) => String(v == null ? '' : v).trim().slice(0, n);
  const r = {
    id: t(d.id, 40), titular: t(d.titular, 100), telefono: t(d.telefono, 30), email: t(d.email, 120), asiste: d.asiste === true,
    ida: d.ida === true, vuelta: d.vuelta === true, alojamiento: t(d.alojamiento, 150), cancion: t(d.cancion, 150), mensaje: t(d.mensaje, 1000),
    personas: (Array.isArray(d.personas) ? d.personas : []).slice(0, 10)
      .map(p => ({ nombre: t(p.nombre, 100), tipo: t(p.tipo, 20), menu: t(p.menu, 20), alergias: t(p.alergias, 350) })).filter(p => p.nombre),
  };
  if (!/^[0-9a-f-]{36}$/i.test(r.id) || !r.titular || !r.personas.length) throw new Error('Datos incompletos');
  return r;
}

function guardar_(r) {
  const sn = v => (v ? 'Sí' : 'No'), fecha = new Date().toISOString();
  const filas = r.personas.map((p, i) => [r.id, fecha, r.titular, r.telefono, r.email, sn(r.asiste), p.nombre, p.tipo, p.menu, p.alergias,
    r.asiste ? sn(r.ida) : '', r.asiste ? sn(r.vuelta) : '', i ? '' : r.alojamiento, i ? '' : r.cancion, i ? '' : r.mensaje].map(texto_));
  conBloqueo_(() => {
    const h = hoja_(HOJA), viejas = filasDe_(h, r.id);
    escribir_(h, filas); // primero se añade y luego se quita lo anterior: nunca se pierde una respuesta
    viejas.reverse().forEach(n => h.deleteRow(n));
  });
}

/** Evita que un texto que empieza por =, +, - o @ se interprete como fórmula. */
function texto_(v) { v = String(v); return /^[=+\-@']/.test(v) ? "'" + v : v; }

function escribir_(h, filas) {
  if (!filas.length) return;
  const ini = h.getLastRow() + 1, falta = ini + filas.length - 1 - h.getMaxRows();
  if (falta > 0) h.insertRowsAfter(h.getMaxRows(), falta);
  h.getRange(ini, 1, filas.length, filas[0].length).setNumberFormat('@').setValues(filas);
}
function filasDe_(h, id) {
  const n = h.getLastRow() - 1; if (n < 1) return [];
  return h.getRange(2, 1, n, 1).getValues().map((f, i) => (String(f[0]) === id ? i + 2 : 0)).filter(Boolean);
}
function quitar_(id) { const h = hoja_(HOJA); filasDe_(h, id).reverse().forEach(n => h.deleteRow(n)); }

function leer_() {
  const h = hoja_(HOJA), n = h.getLastRow() - 1; if (n < 1) return [];
  const grupos = {};
  h.getRange(2, 1, n, COLUMNAS.length).getDisplayValues().forEach(f => {
    const [id, fecha, titular, telefono, email, asiste, nombre, tipo, menu, alergias, ida, vuelta, alojamiento, cancion, mensaje] = f;
    if (!id) return;
    const g = grupos[id] || (grupos[id] = { id, fecha, titular, telefono, email, asiste: asiste === 'Sí', ida: ida === 'Sí', vuelta: vuelta === 'Sí', alojamiento, cancion, mensaje, personas: [] });
    g.personas.push({ nombre, tipo, menu, alergias });
  });
  return Object.values(grupos);
}

function leerLista_() {
  const h = hoja_(HOJA_LISTA), n = h.getLastRow() - 1;
  return n < 1 ? [] : h.getRange(2, 1, n, 1).getDisplayValues().map(f => f[0].trim()).filter(Boolean);
}
function guardarLista_(nombres) {
  const filas = (Array.isArray(nombres) ? nombres : []).slice(0, 1000).map(n => [texto_(String(n).trim().slice(0, 100))]).filter(f => f[0]);
  conBloqueo_(() => {
    const h = hoja_(HOJA_LISTA);
    if (h.getLastRow() > 1) h.getRange(2, 1, h.getLastRow() - 1, 1).clearContent();
    escribir_(h, filas);
  });
}

function hoja_(nombre) {
  const libro = SpreadsheetApp.getActive(); let h = libro.getSheetByName(nombre);
  if (!h) {
    h = libro.insertSheet(nombre);
    const cab = nombre === HOJA ? COLUMNAS : ['Nombre y apellidos'];
    h.getRange(1, 1, 1, cab.length).setValues([cab]).setFontWeight('bold').setBackground('#6d1029').setFontColor('#ffffff');
    h.setFrozenRows(1);
  }
  return h;
}
function conBloqueo_(fn) { const l = LockService.getScriptLock(); l.waitLock(20000); try { fn(); SpreadsheetApp.flush(); } finally { l.releaseLock(); } }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
