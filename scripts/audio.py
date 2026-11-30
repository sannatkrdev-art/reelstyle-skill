"""Sound: voice (cleaned, levelled) + optional music bed ducked under the voice + sound effects on the page's events.
Usage: python audio.py <project dir> <seconds> [music file] [music start seconds]
Events come from <project>/events.json (render.js writes it from the page's EVENTS). Each entry is [time, name] or [time, name, volume].
Where each sound comes from:
  1. SFXDIR=<folder> set and <folder>/<name>.wav (or .mp3) exists -> that file (your own licensed sound).
  2. else a built-in synthesised sound with that name (click, pop, select, correct, swipe, impact).
  3. else the event is skipped with a warning.
volume: 0..1 level for that one sound. Without it a file plays at 0.5 and a built-in sound at its own preset level.
Environment: SFX=1.5 makes all effects louder (1.0 default). MUSICVOL=0.14 sets the music bed level (0.19 default).
Nothing third-party is shipped: the built-in sounds are generated here. Bring your own licensed music and sounds."""
import sys, json, os, subprocess
P=sys.argv[1]; T=float(sys.argv[2]); MUS=sys.argv[3] if len(sys.argv)>3 else None; MS=float(sys.argv[4]) if len(sys.argv)>4 else 0.0
G=float(os.environ.get('SFX','1.0')); MV=float(os.environ.get('MUSICVOL','0.19')); SD=os.environ.get('SFXDIR')
if SD and not os.path.isdir(SD): print(f'warning: SFXDIR {SD} is not a folder; using built-in sounds only'); SD=None
ev=json.load(open(f'{P}/events.json')) if os.path.exists(f'{P}/events.json') else []
SYN={ 'click':("sine=f=1900:d=0.05,afade=t=out:st=0.01:d=0.04",0.10),
      'pop':("sine=f=620:d=0.12,afade=t=out:st=0.02:d=0.10",0.16),
      'select':("sine=f=880:d=0.22,afade=t=out:st=0.04:d=0.18",0.16),'correct':("sine=f=1320:d=0.30,afade=t=out:st=0.05:d=0.25",0.12),
      'swipe':("anoisesrc=d=0.38:c=pink:a=0.8,highpass=f=500,lowpass=f=6000,afade=t=in:st=0:d=0.16,afade=t=out:st=0.18:d=0.20",0.20),
      'impact':("sine=f=58:d=0.5,afade=t=out:st=0.03:d=0.45",0.55) }
def user_file(k):
    if not SD: return None
    for ext in ('wav','mp3'):
        f=os.path.join(SD,f'{k}.{ext}')
        if os.path.isfile(f): return f
    return None
ins=['-i',f'{P}/voice.wav']; fc=(f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=80,acompressor=threshold=-26dB:ratio=3.5:attack=5:release=140:makeup=4,"
    f"loudnorm=I=-12.6:TP=-3.5:LRA=7,atrim=duration={T},asplit=2[vo][key];"); labs=['[vo]']
if MUS:
    ins+=['-i',MUS]; fc+=(f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=start={MS}:duration={T},asetpts=PTS-STARTPTS,volume={MV},afade=t=in:st=0:d=0.3,afade=t=out:st={max(0,T-0.9)}:d=0.9[mus];"
    "[mus][key]sidechaincompress=threshold=0.09:ratio=3:attack=15:release=300[duck];"); labs.append('[duck]')
else: fc+="[key]anullsink;"
nin=len(ins)//2; nf=ns=0; skipped=set()
for i,e in enumerate(sorted(ev,key=lambda e:e[0])):
    t,k=float(e[0]),str(e[1]); v=float(e[2]) if len(e)>2 and e[2] is not None else None; d=int(max(0,t)*1000); f=user_file(k)
    if f:   # a user sound: cut to 2.2 s with a soft tail, set its level, then delay it to its time
        ins+=['-i',f]; fc+=f"[{nin}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=duration=2.2,afade=t=out:st=1.6:d=0.6,volume={(0.5 if v is None else v)*G:.3f},adelay={d}|{d}[s{i}];"; nin+=1; nf+=1
    elif k in SYN:
        src,vol=SYN[k]; fc+=f"{src},aformat=sample_rates=48000:channel_layouts=stereo,volume={(vol if v is None else v)*G:.3f},adelay={d}|{d}[s{i}];"; ns+=1
    else: skipped.add(k); continue
    labs.append(f'[s{i}]')
for k in sorted(skipped): print(f"warning: no sound for '{k}' (not in SFXDIR, not built in); skipped")
fc+=''.join(labs)+f"amix=inputs={len(labs)}:normalize=0:dropout_transition=0,atrim=duration={T},alimiter=limit=0.8:level=0[out]"
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','[out]','-ar','48000',f'{P}/mix.wav'],check=True)
print(f'mix ok, {nf+ns} sounds ({nf} from SFXDIR, {ns} built in), music {"yes" if MUS else "no"}')
