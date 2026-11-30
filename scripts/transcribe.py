"""Word-level transcript.  Usage: python transcribe.py <project dir> [language code, default hi] [hint sentence]
Writes words.json = [[start, end, word], ...] and prints the text with pauses marked, so the agent can time every graphic to a word."""
import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
P=sys.argv[1]; lang=sys.argv[2] if len(sys.argv)>2 else 'hi'; hint=sys.argv[3] if len(sys.argv)>3 else None
# Hinglish: without a hint written in Roman letters, 'hi' comes back in Devanagari. Keep the hint a plain sentence;
# a list of words in the hint gets repeated back as a loop.
if lang=='hi' and not hint: hint='Haan bhai, aaj main tumhe ek cheez dikhata hoon. Yeh tool maine khud banaya hai.'
w=wave.open(f'{P}/voice_16k.wav'); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
m=WhisperModel('medium',device='cpu',compute_type='int8'); out=[]; t0=0.0; N=len(x)/16000
while t0<N-0.3:                       # 14 s windows: long files drift and garble if done in one pass
    seg=x[int(t0*16000):int((t0+14)*16000)]
    segs,_=m.transcribe(seg,language=lang,vad_filter=False,word_timestamps=True,condition_on_previous_text=False,temperature=[0.0,0.2,0.4],compression_ratio_threshold=2.2,initial_prompt=hint)
    ws=[(round(q.start+t0,2),round(q.end+t0,2),q.word.strip()) for s in segs for q in (s.words or [])]
    last=t0+14>=N; keep=ws if last else [q for q in ws if q[0]<t0+12.0]; out+=keep
    if last or not keep: break
    t0=keep[-1][1]
json.dump(out,open(f'{P}/words.json','w'),ensure_ascii=False)
line=''; prev=None
for s,e,wd in out:
    if prev is not None and s-prev>0.35: line+=f' |{s-prev:.1f}s| '
    line+=f'{wd}[{s:.2f}] '; prev=e
print(line)
