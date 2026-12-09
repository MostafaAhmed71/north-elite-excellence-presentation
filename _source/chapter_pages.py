# Report pages as animated, interactive slides (exec'd in gen.py V2)
import json as _j
def page_slides(key, name, dom, kick):
    B = _j.load(open(f'{BASE}/blk_{key}.json'))
    pages = sorted(B); n = len(pages)
    PW, PH = 1413, 1000
    for i, pg in enumerate(pages, 1):
        src = f'img/rep/{key}/{pg}'
        info = B[pg]; blks = ''
        if info['full']:
            body = f'<div class="pgfull"><img class="lz" data-src="{src}" alt=""></div>'
        else:
            bs = sorted(info['b'], key=lambda b: (round(((b[1] + b[3]) / 2) / 0.045), -b[2]))
            for x0, y0, x1, y1 in bs:
                w, h = x1 - x0, y1 - y0
                if w < .004 or h < .004: continue
                k = 'hdr' if (y0 < .02 and y1 < .1 and w > .8) else 'ftr' if (y0 > .9 and w > .6) else 'big' if w * h > .16 else 'n'
                blks += (f'<div class="pgb" data-k="{k}" style="left:{x0*100:.2f}%;top:{y0*100:.2f}%;width:{w*100:.2f}%;height:{h*100:.2f}%">'
                         f'<img class="lz" data-src="{src}" alt="" style="width:{100/w:.3f}%;height:{100/h:.3f}%;left:{-x0/w*100:.3f}%;top:{-y0/h*100:.3f}%"></div>')
            body = f'<img class="pgbase lz" data-src="{src}" alt=""><div class="pgveil"></div>{blks}'
        S(f'''<div class="abs fill" style="background:radial-gradient(ellipse at 50% 45%,#0E4A46 0%,#06211F 60%,#020F0E 100%)"></div>
<div class="abs pgv" style="left:{(1920-PW)//2}px;top:40px;width:{PW}px;height:{PH}px"><div class="pgk">{body}</div></div>
<div class="abs pgside r"><b>{name}</b><span>{kick}</span></div>
<div class="abs pgside l"><b>{i:02d}</b><span>/ {n:02d}</span></div>
<div class="abs pgbar"><i style="height:{i/n*100:.1f}%"></i></div>''', dom=dom, dark=True, cls=f"pg-{key}-{i:02d}")
    return n
