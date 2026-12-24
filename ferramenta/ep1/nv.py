import sherpa_onnx as so,numpy as np
D='/home/claude/ep1/dl/'
_t={}
def eng(k):
  if k not in _t:
    if k=='S':
      d=D+'sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
      m=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=2)
    else:
      d=D+'kokoro-multi-lang-v1_0/'
      m=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',lang='pt-br'),num_threads=2)
    _t[k]=so.OfflineTts(so.OfflineTtsConfig(model=m))
  return _t[k]
def say(k,sid,text,speed=1.,steps=16):
  g=so.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps
  if k=='S':g.extra['lang']='pt'
  a=eng(k).generate(text,g);return np.array(a.samples,dtype=np.float32),a.sample_rate
