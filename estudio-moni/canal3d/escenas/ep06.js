// EP06 (cleaning business): tomas propias en ep06_n1..n3 + todas las de EP01 a EP05 reutilizables por clave.
// Base compartida: ep06_comun.js (elenco, cámaras, utilidades) y lib/sets_ep06.js (sets y piezas). Muestras: ep06_hoja.js.
import {TOMAS as PILOTO} from './ep01_piloto.js';
const q = new URLSearchParams(location.search);
const MODS = ['ep01_n1', 'ep01_n2', 'ep01_n3', 'ep02_n1', 'ep02_n2', 'ep02_n3', 'ep03_n1', 'ep03_n2', 'ep03_n3', 'ep04_n1', 'ep04_n2', 'ep04_n3', 'ep05_n1', 'ep05_n2', 'ep05_n3', 'ep06_n1', 'ep06_n2', 'ep06_n3'];
export default async function (M) {
  const fallos = [];
  // un archivo ep06 que todavía no existe (o que otro agente está a medio escribir) no frena las tomas de los demás
  const ms = await Promise.all(MODS.map(n => import('./' + n + '.js').catch(e => { if (!n.startsWith('ep06') && !/Failed to fetch|not found|ERR_FILE/i.test(e.message)) throw e; fallos.push(n + ': ' + e.message); return {TOMAS: {}} })));
  const TOMAS = Object.assign({}, PILOTO, ...ms.map(m => m.TOMAS || {}));
  const k = q.get('toma'), p = JSON.parse(q.get('p') || '{}'); p.dur = +(q.get('dur') || 5);
  if (!TOMAS[k]) throw new Error('toma? ' + k + ' (no cargaron: ' + fallos.join(' | ') + ')');
  return TOMAS[k](M, p);
}
