import sys
from playwright.sync_api import sync_playwright
w=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1]!='all' else None
W=int(sys.argv[2]) if len(sys.argv)>2 else 960
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':W,'height':W*9//16}); pg.on('console',lambda m:print('C',m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else 0); pg.on('pageerror',lambda e:print('E',e))
    pg.goto('file:///home/claude/tour_wt/tour/index.html?static'); pg.wait_for_selector('body.ready',timeout=40000)
    pg.add_style_tag(content='*{transition:none!important}')
    for i in (w or range(1,pg.evaluate('__tour.n')+1)):
        pg.evaluate(f'new Promise(r=>requestAnimationFrame(()=>{{__tour.go({i-1});r()}}))'); pg.wait_for_timeout(60); pg.screenshot(path=f'/home/claude/t/{i:02d}.jpg',type='jpeg',quality=88)
