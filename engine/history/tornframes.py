"""List in-between frames that optical flow cannot draw cleanly: tornframes.py SPEC [thr] -> 'shot i,i,i' lines. Render those with FR=list ep.py.
score = share of the picture (in 1/1000) where the two warped neighbours still disagree"""
import sys, json, os, cv2, numpy as np
from concurrent.futures import ProcessPoolExecutor
sp = json.load(open(sys.argv[1])); D = sp['frames']; thr = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
have = {int(f[:5]) for f in os.listdir(D) if f[:5].isdigit()}
def one(i):
    cv2.setNumThreads(1)
    p = max(k for k in have if k < i); n = min(k for k in have if k > i); u = (i - p) / (n - p); A, B = (cv2.imread(f'{D}/{k:05d}.jpg') for k in (p, n)); ga, gb = cv2.cvtColor(A, 6), cv2.cvtColor(B, 6)
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f = d.calc(ga, gb, None); b = d.calc(gb, ga, None); h, w = ga.shape; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    wa = cv2.remap(A, X - f[..., 0] * u, Y - f[..., 1] * u, 1, borderMode=cv2.BORDER_REPLICATE); wb = cv2.remap(B, X - b[..., 0] * (1 - u), Y - b[..., 1] * (1 - u), 1, borderMode=cv2.BORDER_REPLICATE)
    r = cv2.GaussianBlur(cv2.absdiff(wa, wb).max(2), (0, 0), 1.5); return i, float((r > 45).mean() * 1000)
if __name__ == '__main__':
    tl = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'b3d', 'tl.json')))
    J = []
    for q in tl:
        a, z = round(q['start'] * 24), round(q['end'] * 24); hv = [k for k in range(a, z) if k in have]
        if hv: J += [(q['shot'], i) for i in range(hv[0], hv[-1]) if i not in have]
    with ProcessPoolExecutor(3) as ex: S = dict(ex.map(one, [i for _, i in J], chunksize=8))
    for q in tl:
        L = [i for s, i in J if s == q['shot'] and S[i] > thr]
        print(q['shot'], len(L), '/', sum(s == q['shot'] for s, _ in J), ','.join(map(str, L)), ' top', sorted(((round(S[i], 1), i) for s, i in J if s == q['shot']), reverse=True)[:4], flush=True)
