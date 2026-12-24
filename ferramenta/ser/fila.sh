# trabalhador de render: ep 2,3,4 e reels conforme as falas ficam prontas
cd /home/claude/ser
for r in $(seq 1 400); do
  for n in 2 3 4; do
    if [ ! -f out/${n}_done ]; then
      python3 eng.py $n r >> out/fila$1.txt 2>&1
      if [ -f out/${n}_seg.json ]; then t=$(python3 -c "import json;print(len(json.load(open('out/${n}_seg.json'))))"); d=$(ls out/${n}_s???.mp4 2>/dev/null | wc -l); [ "$d" = "$t" ] && touch out/${n}_done; fi
    fi
    if [ ! -f out/re$n.mp4 ] && [ -f a$n/r8.wav ] && mkdir out/re$n.lock 2>/dev/null; then python3 reels.py $n r >> out/fila$1.txt 2>&1 || rmdir out/re$n.lock; fi
  done
  [ -f out/2_done ] && [ -f out/3_done ] && [ -f out/4_done ] && [ -f out/re4.mp4 ] && break
  sleep 5
done
echo FIMFILA
