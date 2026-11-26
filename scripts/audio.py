"""Sound: voice (cleaned, levelled) + optional music bed ducked under the voice + simple built-in sounds on the page's events.
Usage: python audio.py <project dir> <seconds> [music file] [music start seconds]
The built-in sounds are synthesised here (a soft tick, a short whoosh, a low thump), so nothing third-party is shipped. Use your own licensed music."""
import sys, json, os, subprocess
P=sys.argv[1]; T=float(sys.argv[2]); MUS=sys.argv[3] if len(sys.argv)>3 else None; MS=float(sys.argv[4]) if len(sys.argv)>4 else 0.0
ev=json.load(open(f'{P}/events.json')) if os.path.exists(f'{P}/events.json') else []
SYN={ 'click':("sine=f=1900:d=0.05,afade=t=out:st=0.01:d=0.04",0.10),
      'pop':("sine=f=620:d=0.12,afade=t=out:st=0.02:d=0.10",0.16),
      'select':("sine=f=880:d=0.22,afade=t=out:st=0.04:d=0.18",0.16),'correct':("sine=f=1320:d=0.30,afade=t=out:st=0.05:d=0.25",0.12),
      'swipe':("anoisesrc=d=0.38:c=pink:a=0.8,highpass=f=500,lowpass=f=6000,afade=t=in:st=0:d=0.16,afade=t=out:st=0.18:d=0.20",0.20),
      'impact':("sine=f=58:d=0.5,afade=t=out:st=0.03:d=0.45",0.55) }
ins=['-i',f'{P}/voice.wav']; fc=(f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=80,acompressor=threshold=-26dB:ratio=3.5:attack=5:release=140:makeup=4,"
    f"loudnorm=I=-12.6:TP=-3.5:LRA=7,atrim=duration={T},asplit=2[vo][key];"); labs=['[vo]']
if MUS:
    ins+=['-i',MUS]; fc+=(f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=start={MS}:duration={T},asetpts=PTS-STARTPTS,volume=0.19,afade=t=in:st=0:d=0.3,afade=t=out:st={max(0,T-0.9)}:d=0.9[mus];"
    "[mus][key]sidechaincompress=threshold=0.09:ratio=3:attack=15:release=300[duck];"); labs.append('[duck]')
else: fc+="[key]anullsink;"
for i,(t,k) in enumerate(sorted(ev)):
    if k not in SYN: continue
    src,vol=SYN[k]; d=int(max(0,t)*1000); fc+=f"{src},aformat=sample_rates=48000:channel_layouts=stereo,volume={vol},adelay={d}|{d}[s{i}];"; labs.append(f'[s{i}]')
fc+=''.join(labs)+f"amix=inputs={len(labs)}:normalize=0:dropout_transition=0,atrim=duration={T},alimiter=limit=0.8:level=0[out]"
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','[out]','-ar','48000',f'{P}/mix.wav'],check=True); print('mix ok,',len(labs)-1-(1 if MUS else 0),'sounds')
