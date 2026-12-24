cd /home/claude/ser
for t in 1 2 3 4 5 6; do for n in 4A 3B 4B; do [ -f a${n%?}/m${n#?}.json ] || python3 musicas.py $n >> out/mus3.txt 2>&1; done; done
