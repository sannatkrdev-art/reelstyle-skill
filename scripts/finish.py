"""Encode the frames with the mix, then run the checks every delivery needs.  Usage: python finish.py <project dir> <frames dir> <out.mp4>
Prints: frame count, any dark or frozen frames, loudness, and writes review.jpg (4 frames a second) to look at."""
import sys, subprocess, re, os, glob
P,FR,OUT=sys.argv[1:4]
EXT='jpg' if glob.glob(f'{FR}/f00000.jpg') else 'png'; CRF=os.environ.get('CRF','16')   # frames may be PNG or JPEG; CRF=20 for a smaller file
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',f'{FR}/f%05d.{EXT}','-i',f'{P}/mix.wav','-c:v','libx264','-crf',CRF,'-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
o=subprocess.run(['ffmpeg','-v','error','-i',OUT,'-vf','signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-','-f','null','-'],capture_output=True,text=True).stdout
ys=[float(v) for v in re.findall(r'YAVG=([\d.]+)',o)]; dark=[i for i,y in enumerate(ys) if y<8]
fz=subprocess.run(['ffmpeg','-v','info','-i',OUT,'-vf','freezedetect=n=0.001:d=0.4','-an','-f','null','-'],capture_output=True,text=True).stderr
lo=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',OUT,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=re.findall(r'I:\s+(-?[\d.]+) LUFS',lo); 
subprocess.run(['ffmpeg','-v','error','-y','-i',OUT,'-vf','fps=4,scale=180:-2,tile=13x4','-frames:v','1','-update','1',f'{P}/review.jpg'],check=True)
print(f"frames {len(ys)} | dark frames {dark[:20] or 'none'} | frozen stretches {len(re.findall('freeze_start',fz))} | loudness {I[-1] if I else '?'} LUFS (target -14) | look at {P}/review.jpg")
sys.exit(1 if dark else 0)
