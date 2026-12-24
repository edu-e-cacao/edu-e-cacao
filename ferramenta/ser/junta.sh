# junta.sh N : junta partes + som + legenda ; reels
cd /home/claude/ser; n=$1
[ -f out/${n}_mix.wav ] || { python3 eng.py $n ev && python3 snd3.py $n >/dev/null 2>&1; }
rm -f out/${n}_l.txt; for f in out/${n}_s???.mp4; do echo "file '$PWD/$f'" >> out/${n}_l.txt; done
ffmpeg -v error -y -f concat -safe 0 -i out/${n}_l.txt -i out/${n}_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart fin/Edu_e_Cacao_Ep$(printf %02d $n)_YouTube.mp4
python3 srt3.py $n 2>/dev/null
ls -la fin | grep Ep$(printf %02d $n); ffprobe -v error -show_entries format=duration -of csv=p=0 fin/Edu_e_Cacao_Ep$(printf %02d $n)_YouTube.mp4
