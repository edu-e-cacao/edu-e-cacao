#!/bin/bash
# produz.sh N ETAPA   etapas: falas | musicas | video | reels | final
cd /home/claude/ser; n=$1; mkdir -p a$n out fin
case $2 in
 falas) python3 tts.py 0 1 $n 2>&1 | grep -E "^$n .*\||FIM|Error";;
 musicas) for q in A B; do [ -f a$n/m$q.json ] || python3 musicas.py $n$q 2>&1 | grep -E "^m|^$n|Error"; done;;
 video) python3 eng.py $n r > out/v1_$n.txt 2>&1 & python3 eng.py $n r > out/v2_$n.txt 2>&1 & wait; t=$(python3 -c "import json;print(len(json.load(open('out/${n}_seg.json'))))"); echo "partes: $(ls out/${n}_s???.mp4 | wc -l) de $t";;
 reels) python3 reels.py $n r 2>&1 | tail -1; bash juntar.sh $n;;
 final) bash junta.sh $n; python3 thumb.py $n; 
  ffmpeg -v error -y -i fin/Edu_e_Cacao_Ep$(printf %02d $n)_YouTube.mp4 -c:v libx264 -preset medium -b:v 1010k -maxrate 2500k -bufsize 5000k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart fin/web_Ep$(printf %02d $n).mp4
  python3 checa.py $n;;
esac
