import json, re, pathlib, os
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parent
items=[x for x in json.loads((root/'platforms.json').read_text(encoding='utf-8')) if x['url']]
with sync_playwright() as p:
    context=p.chromium.launch_persistent_context(str(pathlib.Path.home()/'.north-elite-capture-session'),headless=False,viewport={'width':1920,'height':1080},device_scale_factor=1)
    page=context.pages[0] if context.pages else context.new_page()
    for x in items:
        print('\n',x['name'],x['url'])
        choice=input('Enter to open / s to skip / q to quit: ').strip().lower()
        if choice=='q': break
        if choice=='s': continue
        try:
            page.goto(x['url'],wait_until='domcontentloaded',timeout=30000)
        except Exception as e:
            print('Navigation warning:',e)
        out=root/x['folder']/'screenshots'; out.mkdir(exist_ok=True)
        index=1
        while True:
            print('Navigate manually. Use demo data and hide all personal information BEFORE capture.')
            label=input('Enter a screenshot label, n for next platform, q to quit: ').strip()
            if label.lower()=='q': context.close(); raise SystemExit
            if label.lower()=='n': break
            if not label: label='screen'
            label=re.sub(r'[^\w-]+','-',label)[:50]
            if input('Confirm visible screen is safe to share? y/N: ').strip().lower()!='y': continue
            while (out/f'{index:02d}-{label}.png').exists(): index+=1
            page.screenshot(path=str(out/f'{index:02d}-{label}.png'),animations='disabled',timeout=15000)
            index+=1
    context.close()
