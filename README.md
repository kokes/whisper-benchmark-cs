

- ivysilani jsou nespolehlive, protoze titulky jsou upravovany pro ctivost
- zkusime stenoprotokoly?
  - https://www.psp.cz/eknih/2021ps/audio/2025/05/07/index.htm
     - 11:58 - 12:12	134. schůze, část č. 105 (12:00-12:10)

- TODO: nahral jsem subs, nahrat jeste diffs: 

```
python3 ctd.py -v -q audio https://www.ceskatelevize.cz/porady/10095426857-interview-ct24/225411058041014/
```

(1 sekunda pro Interview CT24)
```
ffmpeg -i audio/porad.mp4 -ar 16000 -ac 1 -c:a pcm_s16le audio/porad.wav
```


```
../whisper.cpp/build/bin/whisper-cli -m ../whisper.cpp/models/ggml-tiny.bin -l cs audio/Interview_ČT24.wav -osrt -of subs/tiny
```

```
git diff --word-diff --no-index audio/interview_ct24/Interview_ČT24.txt subs/interview_ct24/large-v3-turbo-q5_0.txt
```

interview:

- tiny: 31147.16 ms
- medium: 217496.50 ms
- large-v3-turbo-q5_0: 138085.45 ms