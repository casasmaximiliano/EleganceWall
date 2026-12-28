/* Impresiones y clics de YouTube → hoja de cálculo de Google (gratis, solo lectura). 28/12/2026
   Va en un proyecto de Apps Script abierto con la cuenta de Google DUEÑA del canal Bombolín.
   Los pasos están en LEEME.md, en esta misma carpeta. No publica ni cambia nada del canal. */
var API = 'https://youtubereporting.googleapis.com/v1/';
var INFORMES = ['channel_reach_basic_a1', 'channel_reach_combined_a1'];

function pedir_(url, datos) {
  var o = {headers: {Authorization: 'Bearer ' + ScriptApp.getOAuthToken()}, muteHttpExceptions: true};
  if (datos) { o.method = 'post'; o.contentType = 'application/json'; o.payload = JSON.stringify(datos); }
  var r = UrlFetchApp.fetch(url, o);
  if (r.getResponseCode() >= 300) throw new Error(r.getResponseCode() + ': ' + r.getContentText().slice(0, 400));
  return r.getContentText();
}

function trabajos_() { return JSON.parse(pedir_(API + 'jobs')).jobs || []; }

/* 1) Se corre UNA vez: le pide a YouTube los informes y deja la copia diaria programada. */
function empezar() {
  var ya = trabajos_().map(function (t) { return t.reportTypeId; });
  INFORMES.forEach(function (id) { if (ya.indexOf(id) < 0) pedir_(API + 'jobs', {reportTypeId: id, name: 'Bombolin ' + id}); });
  ScriptApp.getProjectTriggers().forEach(function (d) { if (d.getHandlerFunction() === 'copiar') ScriptApp.deleteTrigger(d); });
  ScriptApp.newTrigger('copiar').timeBased().everyDays(1).atHour(4).create();
  Logger.log('LISTO. Los primeros datos llegan en 1 o 2 días, con hasta 30 días para atrás.');
}

/* 2) Corre sola cada madrugada: agrega a la hoja los informes nuevos (uno por día). */
function copiar() {
  var libro = SpreadsheetApp.getActive(), props = PropertiesService.getScriptProperties(), t0 = Date.now();
  trabajos_().filter(function (t) { return INFORMES.indexOf(t.reportTypeId) >= 0; }).forEach(function (t) {
    var hoja = libro.getSheetByName(t.reportTypeId) || libro.insertSheet(t.reportTypeId), pag = '', lista = [];
    do {
      var r = JSON.parse(pedir_(API + 'jobs/' + t.id + '/reports?pageSize=100' + (pag ? '&pageToken=' + pag : '')));
      lista = lista.concat(r.reports || []); pag = r.nextPageToken;
    } while (pag);
    lista.sort(function (a, b) { return a.startTime < b.startTime ? -1 : 1; }).forEach(function (inf) {
      if (props.getProperty('r' + inf.id) || Date.now() - t0 > 280000) return;   // ya copiado, o se acaba el tiempo (sigue mañana)
      var f = Utilities.parseCsv(pedir_(inf.downloadUrl));
      if (!hoja.getLastRow() && f.length) hoja.appendRow(f[0]);
      if (f.length > 1) hoja.getRange(hoja.getLastRow() + 1, 1, f.length - 1, f[0].length).setValues(f.slice(1));
      props.setProperty('r' + inf.id, '1');
    });
  });
}
