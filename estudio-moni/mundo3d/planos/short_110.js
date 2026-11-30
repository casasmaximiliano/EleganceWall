// Short 110 · Facturé $1.200 manejando… y gané $500 — vertical, Autito estacionado en el cordón y Moni en la vereda.
const AUTO = {moni: 'veredaAuto', car: 'cordon'};
const TWO = {p: [2.9, 3.5, 4.6], look: [2.8, 2.2, -4.3], fov: 48};
const CM = (g, a = .3) => ({loc: 'calle', cam: 'close:moni', camOpt: {angle: a, dist: 8.6, fov: 44}, cast: AUTO, gesture: g});
const CC = (g, a = -.3) => ({loc: 'calle', cam: 'close:car', camOpt: {angle: a, dist: 8.6, fov: 44}, cast: AUTO, gesture: g});
module.exports = {
  0: [[1, Object.assign(CC({car: 'armsUp'}, -.2), {push: .12})]],
  1: [[1, {loc: 'calle', cam: TWO, cast: AUTO, gesture: {moni: 'no'}, push: .1}]],
  2: [[1, CM({moni: 'count'})]],
  3: [[.5, CM({moni: 'count'}, .15)], [1, {loc: 'calle', cam: TWO, cast: AUTO, push: .08}]],
  4: [[1, CC({car: 'palmsUp'})]],
  5: [[1, Object.assign(CM({moni: 'open'}, .35), {push: .12})]],
  6: [[1, Object.assign(CC({car: 'armsUp'}, -.25), {push: .1})]],
};
