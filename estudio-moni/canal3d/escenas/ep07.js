// EP07 (expendedoras, Tulsa): tomas propias en ep07_n1..n3 + todas las de EP01 a EP06 reutilizables por clave.
// Base compartida: ep07_comun.js (elenco, cámaras, utilidades) y lib/sets_ep07.js (sets y piezas). Muestras: ep07_hoja.js.
import {TOMAS as PILOTO} from './ep01_piloto.js';
const q = new URLSearchParams(location.search);
const MODS = [1, 2, 3, 4, 5, 6, 7].flatMap(e => [1, 2, 3].map(n => 'ep0' + e + '_n' + n));
export default async function (M) {
  const fallos = [];
  // un archivo ep07 que todavía no existe (o que otro agente está a medio escribir) no frena las tomas de los demás
  const ms = await Promise.all(MODS.map(n => import('./' + n + '.js').catch(e => { if (!n.startsWith('ep07') && !/Failed to fetch|not found|ERR_FILE/i.test(e.message)) throw e; fallos.push(n + ': ' + e.message); return {TOMAS: {}} })));
  const TOMAS = Object.assign({}, PILOTO, ...ms.map(m => m.TOMAS || {}));
  const k = q.get('toma'), p = JSON.parse(q.get('p') || '{}'); p.dur = +(q.get('dur') || 5);
  if (!TOMAS[k]) throw new Error('toma? ' + k + ' (no cargaron: ' + fallos.join(' | ') + ')');
  return TOMAS[k](M, p);
}
