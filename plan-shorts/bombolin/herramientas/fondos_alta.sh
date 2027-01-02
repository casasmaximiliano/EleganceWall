#!/bin/bash
# Fondos en alta: mismo encuadre y profundidad, color más grande. Uso: fondos_alta.sh DESTINO ORIGEN ANCHO tema_vista…
# DESTINO queda con el color nuevo y enlaces al json y la profundidad de ORIGEN. Salta lo ya hecho. Un Blender por corrida.
D=$1; O=$2; A=$3; shift 3; cd "$(dirname "$0")/.."; . ./env_motor.sh; cd 3d; mkdir -p $D/trabajo_$$
for b in "$@"; do v=${b##*_}; t=${b%_*}
  [ -s $D/$b.png ] && [ ! -L $D/$b.png ] && continue
  i=$(date +%s); BOMBOLIN_ANCHO=$A BOMBOLIN_BG3D= nice timeout 5400 python3 vistas.py $D/trabajo_$$ $t --vistas $v --force > $D/trabajo_$$/$b.log 2>&1
  if grep -q "^OK $t $v" $D/trabajo_$$/$b.log; then rm -f $D/$b.png; mv $D/trabajo_$$/$b.png $D/$b.png; for x in _z.png .json; do [ -e $D/$b$x ] || ln -s $O/$b$x $D/$b$x; done; echo "LISTA $b $(( $(date +%s)-i )) s"
  else echo "FALLA $b: $(tail -2 $D/trabajo_$$/$b.log)"; fi
done
