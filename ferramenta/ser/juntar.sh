cd /home/claude/ser; n=$1; python3 reels.py $n ev; python3 sndr.py $n 2>&1 | tail -1 | cut -c1-200
ffmpeg -v error -y -i out/re$n.mp4 -i out/re${n}_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart fin/Edu_e_Cacao_Ep$(printf %02d $n)_Convite_Reels.mp4; ls -la fin | grep Reels
