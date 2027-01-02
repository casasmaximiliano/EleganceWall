#!/bin/bash
# Vuelve a renderizar todo lo que usa el motor (si el contenedor se reinicia y se pierde la carpeta de renders).
# Uso: bash reconstruir.sh [paso ...]   pasos: sprites invitados rig caras objetos moviles fondos vistas reyes siluetas carrera
cd "$(dirname "$0")"; . ./env_motor.sh; B=$BOMBOLIN_BASE; mkdir -p $B
P=${*:-"sprites invitados rig caras objetos moviles fondos vistas reyes siluetas carrera"}
r() { echo "== $(date +%H:%M) $*"; python3 "$@" || echo "!! FALLÓ: $*"; }
for p in $P; do case $p in
  sprites) r 3d/modelos.py $BOMBOLIN_SPRITES3D; r 3d/variantes.py $BOMBOLIN_SPRITES3D ;;
  invitados) r 3d/invitados.py $BOMBOLIN_GUESTS3D; r 3d/rosaura.py $BOMBOLIN_GUESTS3D 0-47
    for e in miedo risa sorpresa verguenza; do BOMBOLIN_CARA=$e r 3d/invitados.py $BOMBOLIN_GUESTS3D "Añito" "Añito orejeras"; done
    BOMBOLIN_CARA=risa r 3d/invitados.py $BOMBOLIN_GUESTS3D Nino Copito; BOMBOLIN_CARA=sorpresa r 3d/invitados.py $BOMBOLIN_GUESTS3D Lolo Rorro ;;
  rig) r 3d/partes.py $BOMBOLIN_RIG; r 3d/perfiles.py $BOMBOLIN_RIG; r 3d/pies.py $BOMBOLIN_RIG ;;
  caras) export BOMBOLIN_HD=160; r 3d/caras.py $BOMBOLIN_RIG; r 3d/poses.py $BOMBOLIN_RIG; bash 3d/caras_rorro.sh risa miedo sorpresa triste verguenza
    for w in PIPO TOTO LULA ZUMBI ABU; do r 3d/caras_lado.py $BOMBOLIN_RIG $w leve,tres4,perfil risa,miedo,sorpresa,triste,enojo,verguenza; done
    r 3d/boca_enojo_lula.py $BOMBOLIN_RIG/LULA $BOMBOLIN_RIG/LULA ;;  # siempre al final: le saca la sonrisa a Lula enojada
  moviles) (cd 3d; r girar.py $BOMBOLIN_OBJ3D columpio31,tabla31 16) ;;
  objetos) for f in 3d/objetos.py 3d/objetos[0-9]*.py 3d/contenedores.py; do r $f $BOMBOLIN_OBJ3D; done; r 3d/rodar.py $BOMBOLIN_OBJ3D ball ;;
  fondos) r 3d/escenarios.py $BOMBOLIN_BG3D ;;
  vistas) r 3d/vistas.py $BOMBOLIN_VISTAS ${VISTAS_TEMAS:-room bath meadow night playa plaza valle_dinos valle_tarde valle_noche noche_playa noche_plaza noche_bosque noche_nieve casaabu snow bosque cocina cuarto_noche}
    r 3d/desierto.py $BOMBOLIN_VISTAS desierto desierto_seco noche_desierto noche_desierto_seco; r 3d/ventana_noche.py $BOMBOLIN_VISTAS ;;  # si se rehace un fondo de afuera sobre uno viejo: 3d/cielo_z.py
  reyes) r 3d/invitados39.py $BOMBOLIN_GUESTS3D   # Reyes Magos y Camilo (4 y 5/1): cuerpos, caras, poses y costados
    for e in triste risa enojo sorpresa miedo verguenza; do BOMBOLIN_CARA=$e r 3d/invitados39.py $BOMBOLIN_GUESTS3D; done
    for w in Camilo "Camilo corona" Melchor Gaspar Baltasar; do BOMBOLIN_HD=160 r 3d/rig39.py $BOMBOLIN_RIG "$w" --orient tres4,perfil; done ;;
  siluetas) r herramientas/siluetas.py $BOMBOLIN_GUESTS3D $BOMBOLIN_OBJ3D Rorro Tricerátops Braquiosaurio Camilo Rugi Caracol Pingüino Jirafa Elefante Gallina Rosaura Melchor ;;
  carrera) r 3d/carrera.py $BOMBOLIN_BG3D ;;
esac; done; echo "== $(date +%H:%M) LISTO"
