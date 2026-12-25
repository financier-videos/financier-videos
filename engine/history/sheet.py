import cv2,glob,numpy as np,sys
L=[cv2.resize(cv2.imread(f),(300,533)) for f in sorted(glob.glob(sys.argv[1]+'/*.jpg'),key=lambda p:__import__('os').path.getmtime(p))]
n=int(sys.argv[3]) if len(sys.argv)>3 else 6
while len(L)%n: L.append(L[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
