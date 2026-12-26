// EP04 (gym): tomas propias en ep04_n1..n3 + todas las de EP01, EP02 y EP03 reutilizables por clave.
// Base compartida: ep04_comun.js (elenco, caras, multitud) y lib/sets_gimnasio.js (sets y piezas). Hojas de muestra: ep04_elenco.js.
// Las tomas salen de ep01_piloto.js (A…L) y de los módulos por nivel escenas/ep01_*.js que exportan TOMAS = {clave: async (M, p) => ({camara(t)})}.
// p.dur = duración de la toma en el video (la cámara debe usarla para su recorrido). t es local (arranca en 0).
import {TOMAS as PILOTO} from './ep01_piloto.js';
const q = new URLSearchParams(location.search);
const MODS = ['ep01_n1', 'ep01_n2', 'ep01_n3', 'ep02_n1', 'ep02_n2', 'ep02_n3', 'ep03_n1', 'ep03_n2', 'ep03_n3', 'ep04_n1', 'ep04_n2', 'ep04_n3'];
export default async function (M) {
  const ms = await Promise.all(MODS.map(n => import('./' + n + '.js').catch(e => { if (!/Failed to fetch|not found|ERR_FILE/i.test(e.message)) throw e; return {TOMAS: {}} })));
  const TOMAS = Object.assign({}, PILOTO, ...ms.map(m => m.TOMAS || {}));
  const k = q.get('toma'), p = JSON.parse(q.get('p') || '{}'); p.dur = +(q.get('dur') || 5);
  if (!TOMAS[k]) throw new Error('toma? ' + k + ' (hay: ' + Object.keys(TOMAS).join(',') + ')');
  return TOMAS[k](M, p);
}
