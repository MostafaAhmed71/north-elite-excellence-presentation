# x4 KIT — shared helpers for native platform chapters (v3). exec'd by chapter_<key>3.py inside gen.py.
# Deck identity: cream light slides + petrol dark heroes. NO geometric backgrounds. See ANTIGRAVITY_PROMPT.md
P_, O_, G_, M_, I_, MU = C['petrol'], C['oranget'], C['gold'], C['mintt'], C['ink'], C['muted']
import math
# ---- chapter state: call begin() at the top of every chapter_<key>3.py and end() at the bottom ----
_K = dict(ar='', en='', tot=0, key='', dom=1, n=0)
def begin(ar, en, tot, key, dom):
    """ar: Arabic platform name (footer + kicker), en: Latin name, tot: slide count, key: css/hash prefix (unique), dom: evaluation domain 1..4"""
    _K.update(ar=ar, en=en, tot=tot, key=key, dom=dom, n=0)
def X(html, cls, dark=False):
    _K['n'] += 1
    S(html + f'<div class="abs x3pg">{_K["ar"]} {_K["en"]} · <b>{_K["n"]:02d}</b> / {_K["tot"]}</div>', dom=_K['dom'], dark=dark,
      cls=f"{_K['key']}-{_K['n']:02d} {cls}" + (" bg-ink x4dk" if dark else ""))
def end():
    assert _K['n'] == _K['tot'], f"{_K['en']}: built {_K['n']} slides but begin() said {_K['tot']}"

def H(sec, title, lead="", top=70, w=1680, dk=False):
    l = f'<div class="abs x3lead" style="right:120px;top:{top + 150}px;width:{w}px" data-a="up">{lead}</div>' if lead else ''
    col = G_ if dk else O_
    tc = ';color:#fff' if dk else ''
    return (f'<div class="abs kick" style="right:120px;top:{top}px;color:{col}" data-a="up">مبادرة {_K["ar"]} · {sec}</div>'
            f'<div class="abs h1" style="right:120px;top:{top + 44}px;width:{w}px;font-size:66px{tc}" data-a="up">{title}</div>{l}')

BL = lambda: f'<div class="abs blob" style="left:-260px;bottom:-320px;width:900px;height:900px;background:{G_};opacity:.13"></div>'
DK = lambda: (f'<div class="abs blob" style="right:-300px;top:-340px;width:1000px;height:1000px;background:#0E8A83;opacity:.35"></div>'
              f'<div class="abs blob" style="left:-300px;bottom:-380px;width:900px;height:900px;background:{O_};opacity:.16"></div><div class="abs x4spot"></div>')

_IC = {
 'search': '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
 'bulb': '<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>',
 'key': '<circle cx="7.5" cy="15.5" r="4.5"/><path d="M10.7 12.3L21 2M16 7l3 3M15 8l2-2"/>',
 'users': '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M16 4a4 4 0 0 1 0 8M22 21a7 7 0 0 0-5-6.7"/>',
 'chat': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 21l1.9-5.4A8 8 0 1 1 21 12z"/>',
 'monitor': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'game': '<rect x="2" y="7" width="20" height="11" rx="5"/><path d="M7 11v3M5.5 12.5h3M15 12h.01M18 13h.01"/>',
 'shield': '<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z"/><path d="M9 12l2 2 4-4"/>',
 'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 'chart': '<path d="M3 3v18h18M7 15l4-4 3 3 5-6"/>',
 'file': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
 'flag': '<path d="M4 22V3M4 4h13l-2 4 2 4H4"/>',
 'check': '<path d="M20 6L9 17l-5-5"/>',
 'heart': '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/>',
 'link': '<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 'book': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
 'home': '<path d="M3 10l9-7 9 7v11H3z"/><path d="M9 21v-6h6v6"/>',
 'star': '<path d="M12 2l3 6.5 7 .8-5.2 4.8 1.5 7L12 17.6 5.7 21l1.5-7L2 9.3l7-.8z"/>',
 'refresh': '<path d="M21 12a9 9 0 1 1-3-6.7L21 8M21 3v5h-5"/>',
 'eye': '<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8S1 12 1 12z"/><circle cx="12" cy="12" r="3"/>',
 'pen': '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
 'layers': '<path d="M12 2l10 5-10 5L2 7z"/><path d="M2 12l10 5 10-5M2 17l10 5 10-5"/>',
}
def IC(n, s=34, c='currentColor', w=2):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{_IC[n]}</svg>'

# ---- x5: live product-tour components (browser + phone mockups) ----
def BR(img, url, x, y, w, h, side='left', tall=False, a='zoom', extra=''):
    """Browser-window mockup. img relative to img/. tall=True → slow vertical auto-scroll, else slow Ken-Burns zoom."""
    return (f'<div class="abs x5br" style="{side}:{x}px;top:{y}px;width:{w}px;height:{h}px{extra}" data-a="{a}">'
            f'<div class="bar"><i></i><i></i><i></i><span>{IC("shield", 15, "#1E9C8D", 2.4)} {url}</span></div>'
            f'<div class="vp"><img class="{"scr" if tall else "kb"}" src="img/{img}" data-lb="img/{img}" alt=""></div></div>')
def PH(img, x, y, w=300, h=610, side='left', a='zoom', extra=''):
    """Phone mockup with auto-scrolling page."""
    return (f'<div class="abs x5ph" style="{side}:{x}px;top:{y}px;width:{w}px;height:{h}px{extra}" data-a="{a}">'
            f'<div class="scrn"><img class="scr" src="img/{img}" data-lb="img/{img}" alt=""></div></div>')
def FEAT(items, x, y, w, dk=False, side='right'):
    """Numbered feature callouts: items = [(title, text, color)]"""
    return (f'<div class="abs x5feat{" dk" if dk else ""}" style="{side}:{x}px;top:{y}px;width:{w}px">' +
            ''.join(f'<div data-a="up" style="--c:{c}"><b>{i + 1:02d}</b><div><h5>{t}</h5><p>{d}</p></div></div>' for i, (t, d, c) in enumerate(items)) + '</div>')
