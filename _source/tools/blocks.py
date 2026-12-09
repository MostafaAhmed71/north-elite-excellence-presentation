import sys, json, glob, os, numpy as np, cv2
def xycut(m, x0, y0, x1, y1, out, depth=0, minr=3, minc=6):
    sub = m[y0:y1, x0:x1]
    if sub.sum() == 0: return
    rows = np.where(sub.any(1))[0]; cols = np.where(sub.any(0))[0]
    y0, y1 = y0 + rows[0], y0 + rows[-1] + 1; x0, x1 = x0 + cols[0], x0 + cols[-1] + 1
    sub = m[y0:y1, x0:x1]
    def gaps(prof, ming):
        g = []; run = 0; start = 0
        for i, v in enumerate(prof):
            if v == 0:
                if run == 0: start = i
                run += 1
            else:
                if run >= ming: g.append((start, i))
                run = 0
        return g
    if depth < 6:
        rg = gaps(sub.any(1), minr)
        if rg:
            cuts = [0] + [ (a + b) // 2 for a, b in rg ] + [sub.shape[0]]
            for a, b in zip(cuts, cuts[1:]): xycut(m, x0, y0 + a, x1, y0 + b, out, depth + 1)
            return
        cg = gaps(sub.any(0), minc)
        if cg:
            cuts = [0] + [ (a + b) // 2 for a, b in cg ] + [sub.shape[1]]
            for a, b in zip(cuts, cuts[1:]): xycut(m, x0 + a, y0, x0 + b, y1, out, depth + 1)
            return
    out.append([x0, y0, x1, y1])
def blocks(path):
    im = cv2.imread(path); H, W = im.shape[:2]
    sm = cv2.resize(im, (480, int(H * 480 / W)), interpolation=cv2.INTER_AREA)
    border = np.concatenate([sm[0], sm[-1], sm[:, 0], sm[:, -1]])
    bg = np.median(border, axis=0)
    m = (np.abs(sm.astype(int) - bg).sum(2) > 45).astype(np.uint8)
    if m.mean() > 0.5: return [[0, 0, 1, 1]], True
    m = cv2.dilate(m, np.ones((2, 3), np.uint8))
    out = []; xycut(m, 0, 0, m.shape[1], m.shape[0], out)
    SW, SH = m.shape[1], m.shape[0]
    out = [b for b in out if (b[2]-b[0])*(b[3]-b[1]) > 12]
    # merge consecutive thin pieces in same row band to limit count
    while len(out) > 34:
        best = None
        for i in range(len(out)-1):
            a, b = out[i], out[i+1]
            area = (max(a[2],b[2])-min(a[0],b[0]))*(max(a[3],b[3])-min(a[1],b[1]))
            if best is None or area < best[0]: best = (area, i)
        i = best[1]; a, b = out[i], out[i+1]
        out[i] = [min(a[0],b[0]), min(a[1],b[1]), max(a[2],b[2]), max(a[3],b[3])]; out.pop(i+1)
    return [[round(max(0,x0-1)/SW,4), round(max(0,y0-1)/SH,4), round(min(SW,x1+1)/SW,4), round(min(SH,y1+1)/SH,4)] for x0,y0,x1,y1 in out], False
res = {}
for f in sorted(glob.glob(sys.argv[1] + '/p-*.jpg')):
    b, full = blocks(f); res[os.path.basename(f)] = {"b": b, "full": full}
json.dump(res, open(sys.argv[2], 'w'))
print(' '.join(f"{k[2:4]}:{'F' if v['full'] else len(v['b'])}" for k, v in res.items()))
