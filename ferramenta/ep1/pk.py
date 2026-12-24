import sherpa_onnx as so,numpy as np,librosa,re,difflib
d='/home/claude/ep1/dl/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
R=so.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',model_type='nemo_transducer',num_threads=2)
def rec(x,sr):
  y=librosa.resample(np.asarray(x,np.float32),orig_sr=sr,target_sr=16000) if sr!=16000 else x
  s=R.create_stream();s.accept_waveform(16000,np.pad(y,(3200,6400)));R.decode_stream(s);r=s.result;return r.text,[(t,a-.2) for t,a in zip(r.tokens,r.timestamps)]
nm=lambda s:re.sub(r'[^a-zà-ú]','',s.lower())
def score(x,sr,t):h=rec(x,sr)[0];return difflib.SequenceMatcher(None,nm(h),nm(t)).ratio(),h
