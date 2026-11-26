"""Person cut-out for every frame (macOS, Apple Vision), then the finishing pass.  Usage: python mask.py <project dir>
Other systems: put your own RGBA cut-outs in <project>/mask/out/f00000.png ... and run clean_mask.py."""
import os, sys, glob, subprocess, platform
from concurrent.futures import ThreadPoolExecutor
P=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__))
if platform.system()!='Darwin': sys.exit('The built-in mask needs macOS. Supply mask/out frames yourself, or use a layout without a cut-out.')
jobs=[(f,f'{P}/mask/out/'+os.path.basename(f)) for f in sorted(glob.glob(f'{P}/mask/in/*.png'))]
def run(j):
    if not os.path.exists(j[1]): subprocess.run([sys.executable,HERE+'/mask_mac.py',j[0],j[1]],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
with ThreadPoolExecutor(2) as ex: list(ex.map(run,jobs))
done=len(glob.glob(f'{P}/mask/out/*.png')); print('cut-outs',done,'of',len(jobs))
if done==len(jobs): subprocess.run([sys.executable,HERE+'/clean_mask.py',P],check=True)
