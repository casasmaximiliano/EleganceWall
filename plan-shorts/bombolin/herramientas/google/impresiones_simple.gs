/* Impresiones y clics de YouTube → hoja de cálculo (gratis, solo lectura). Versión simple, 29/12/2026.
   Se pega en script.google.com con la cuenta DUEÑA del canal Bombolín. Pasos en LEEME.md.
   No publica ni cambia nada del canal. */
var MET = 'videoThumbnailImpressions,videoThumbnailImpressionsClickRate';

function dia_(atras) { return Utilities.formatDate(new Date(Date.now() - atras * 864e5), 'America/Los_Angeles', 'yyyy-MM-dd'); }

function hoja_() {
  var p = PropertiesService.getScriptProperties(), id = p.getProperty('hoja');
  if (id) return SpreadsheetApp.openById(id).getSheets()[0];
  var l = SpreadsheetApp.create('Datos YouTube Bombolín');
  p.setProperty('hoja', l.getId());
  l.getSheets()[0].appendRow(['día', 'video', 'impresiones', 'porcentaje de clics']);
  return l.getSheets()[0];
}

function leer_(dia) {
  var r = YouTubeAnalytics.Reports.query({ids: 'channel==MINE', startDate: dia, endDate: dia, dimensions: 'video',
    metrics: MET, sort: '-videoThumbnailImpressions', maxResults: 50});
  return (r.rows || []).map(function (f) { return [dia, f[0], f[1], f[2]]; });
}

/* Se corre UNA vez a mano: trae los últimos 30 días y deja la copia diaria programada. */
function empezar() {
  leer_(dia_(4));                       // si YouTube no lo permite, el error sale acá y no se crea nada
  copiar_(30);
  ScriptApp.getProjectTriggers().forEach(function (d) { ScriptApp.deleteTrigger(d); });
  ScriptApp.newTrigger('copiar').timeBased().everyDays(1).atHour(4).create();
  Logger.log('LISTO. Hoja creada: Datos YouTube Bombolín');
}

/* Corre sola cada madrugada: vuelve a leer los últimos 5 días, porque YouTube los corrige. */
function copiar() { copiar_(5); }

function copiar_(dias) {
  var h = hoja_(), desde = dia_(dias), nuevas = [];
  for (var i = dias; i >= 1; i--) nuevas = nuevas.concat(leer_(dia_(i)));
  var viejas = h.getDataRange().getDisplayValues().slice(1).filter(function (f) { return f[0] && f[0] < desde; });
  var todo = viejas.concat(nuevas);
  if (!nuevas.length) return;
  h.getRange(2, 1, h.getMaxRows() - 1, 1).setNumberFormat('@');
  if (h.getLastRow() > 1) h.getRange(2, 1, h.getLastRow() - 1, 4).clearContent();
  h.getRange(2, 1, todo.length, 4).setValues(todo);
}
