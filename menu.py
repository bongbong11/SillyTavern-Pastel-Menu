#!/usr/bin/env python3
import argparse, json, shutil, unicodedata
from pathlib import Path
P=Path(__file__).resolve().parent
C={'lav':'203;184;237','mint':'168;220;197','pink':'235;180;209','blue':'169;200;250','gold':'246;221;165','gray':'155;155;175'}
def paint(s,c): return f'\033[38;2;{C[c]}m{s}\033[0m'
def cells(s): return sum(0 if unicodedata.combining(c) else 2 if unicodedata.east_asian_width(c) in ('W','F') else 1 for c in s)
def fit(s,n):
    out=''
    for c in s:
        if cells(out+c)>n: break
        out+=c
    return out+' '*max(0,n-cells(out))
def center(s,n): return fit(' '*max(0,(n-cells(s))//2)+s,n)
def render(cfg,mode,cols):
    mobile=mode=='mobile' or (mode=='auto' and cols<76)
    w=max(10,min(cols-1,48 if mobile else 76)); framed=not mobile
    inner=w-2 if framed else w
    def line(c='lav'): print(paint(('+'+'-'*inner+'+') if framed else '-'*w,c))
    def row(s='',c='gray',mid=False):
        body=center(s,inner) if mid else fit(s,inner)
        print((paint('|','lav') if framed else '')+paint(body,c)+(paint('|','lav') if framed else ''))
    line(); row(cfg['title'],'lav',True); row(cfg.get('subtitle',''),'blue',True); line('mint')
    for s,c in [('.    *      .    ☾','gold'),('/'+chr(92)+'_/'+chr(92),'pink'),('( o.o )','pink'),('( u u )~','pink'),('✿    ❀    ✿    ❀','mint')]: row(s,c,True)
    for i,g in enumerate(cfg['groups']):
        c=['lav','mint','blue','pink','gold'][i%5]; line(c); row(' '+g['title'],c)
        items=[f"{x['id']:02d}. {x['label']}" for x in g['items']]
        if not mobile and inner>=60:
            for j in range(0,len(items),2): row(fit(' '+items[j],inner//2)+(items[j+1] if j+1<len(items) else ''))
        else:
            for item in items: row(' '+item)
    line(); row(' 00. 메뉴 종료'); line()
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--mode',choices=['auto','pc','mobile'],default='auto'); a.add_argument('--config',type=Path,default=P/'config.json'); a.add_argument('--preview',action='store_true'); a.add_argument('--width',type=int); args=a.parse_args()
    cfg=json.loads(args.config.read_text(encoding='utf-8'))
    while True:
        render(cfg,args.mode,args.width or shutil.get_terminal_size((80,24)).columns)
        if args.preview: break
        try: choice=input('번호 선택: ').strip()
        except (EOFError,KeyboardInterrupt): break
        if choice in ('0','00'): break
        print('디자인 템플릿: 실제 명령어는 연결되어 있지 않습니다.')
        try: input('Enter: 메뉴로 돌아가기')
        except (EOFError,KeyboardInterrupt): break
