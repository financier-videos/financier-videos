"""remove 1-2 px dark seam lines on green ground in rendered frames: seamfix.py SRC DST first last  (copies frames, repaired where a long thin dark line is found)"""
import sys, os, cv2, numpy as np
from multiprocessing import Pool
S, D, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
def fix(i):
    p = f'{S}/{i:05d}.jpg'; im = cv2.imread(p)
    if im is None: return 0
    h, w = im.shape[:2]; k = np.ones((7, 7), np.uint8); cl = cv2.morphologyEx(im, cv2.MORPH_CLOSE, k); g, gc = cv2.cvtColor(im, 6).astype(int), cv2.cvtColor(cl, 6).astype(int); hs = cv2.cvtColor(cl, cv2.COLOR_BGR2HSV)
    m = ((gc - g > 5) & (hs[..., 0] > 26) & (hs[..., 0] < 62) & (hs[..., 1] > 60)).astype(np.uint8); m[:int(h * .52)] = 0
    Ls = cv2.HoughLinesP(m * 255, 1, np.pi / 360, 60, minLineLength=85, maxLineGap=8); out = np.zeros((h, w), np.uint8); c = 0
    for q in (Ls.reshape(-1, 4) if Ls is not None else []): cv2.line(out, (int(q[0]), int(q[1])), (int(q[2]), int(q[3])), 255, 4); c += 1
    out = cv2.bitwise_and(out, cv2.dilate(m, np.ones((5, 5), np.uint8)) * 255)
    hv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); ng = ((hv[..., 0] < 22) | (hv[..., 0] > 70) | (hv[..., 1] < 55)).astype(np.uint8); ng = cv2.morphologyEx(ng, cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)); out[cv2.dilate(ng, np.ones((11, 11), np.uint8)) > 0] = 0
    if c: im = cv2.inpaint(im, cv2.dilate(out, np.ones((2, 2), np.uint8)), 3, cv2.INPAINT_TELEA)
    cv2.imwrite(f'{D}/{i:05d}.jpg', im, [1, 95]); return c
if __name__ == '__main__':
    os.makedirs(D, exist_ok=True)
    with Pool(3) as P: r = P.map(fix, range(a, b + 1), chunksize=8)
    print('frames', len(r), 'with lines', sum(1 for x in r if x))
