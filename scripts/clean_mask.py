# Finishing pass on the person mask: drop stray islands, steady it over time, pull the edge in so no room colour shows,
# and make a smooth, even outline shape for sticker-style looks.
import cv2, numpy as np, os, glob, sys
P=sys.argv[1] if len(sys.argv)>1 else '.'; os.chdir(P); os.makedirs('pc2',exist_ok=True); os.makedirs('ol',exist_ok=True)
N=len(glob.glob('mask/out/*.png')); A=[]
for i in range(N):
    a=cv2.imread(f'mask/out/f{i:05d}.png',cv2.IMREAD_UNCHANGED)[...,3]
    n,lab,st,_=cv2.connectedComponentsWithStats((a>110).astype(np.uint8),8)
    if n>1:
        big=1+int(np.argmax(st[1:,cv2.CC_STAT_AREA])); keep=np.zeros_like(a,bool)
        for k in range(1,n):
            if st[k,cv2.CC_STAT_AREA]>=0.06*st[big,cv2.CC_STAT_AREA]: keep|=(lab==k)
        keep=cv2.dilate(keep.astype(np.uint8),np.ones((5,5),np.uint8))>0     # keep the soft edge of the kept parts
        a=np.where(keep,a,0).astype(np.uint8)
    # fill holes: background that does not reach the top or the sides is a gap in the cut-out (body continues below the frame)
    nb,lb,sb,_=cv2.connectedComponentsWithStats((a<128).astype(np.uint8),4); H,W=a.shape
    for k in range(1,nb):
        x,y,w,h=sb[k,0],sb[k,1],sb[k,2],sb[k,3]
        if y>0 and x>0 and x+w<W: a[lb==k]=255
    A.append(a.astype(np.float32))
k7=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))
for i in range(N):
    p=A[max(0,i-1)]; q=A[i]; r=A[min(N-1,i+1)]; a=(p+2*q+r)/4.0                  # steady over 3 frames
    a=cv2.erode(a,k7); a=cv2.GaussianBlur(a,(0,0),1.8); a=np.clip((a-40)*1.35,0,255) # pull in ~3 px, soft edge
    bgr=cv2.imread(f'bj/f{i:05d}.jpg'); out=np.dstack([bgr,a.astype(np.uint8)]); cv2.imwrite(f'pc2/f{i:05d}.png',out,[cv2.IMWRITE_PNG_COMPRESSION,3])
    # smooth outline: grow by ~13 px, then blur + threshold so small bumps and gaps disappear
    s=cv2.dilate((a>128).astype(np.uint8)*255,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27))); s=cv2.GaussianBlur(s,(0,0),7); s=np.clip((s.astype(np.float32)-110)*6,0,255); s=cv2.GaussianBlur(s,(0,0),1.2)
    cv2.imwrite(f'ol/f{i:05d}.png',np.dstack([np.full_like(bgr,255),s.astype(np.uint8)]),[cv2.IMWRITE_PNG_COMPRESSION,3])
print('done',len(glob.glob('pc2/*.png')),len(glob.glob('ol/*.png')))
