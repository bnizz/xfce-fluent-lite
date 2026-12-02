#!/usr/bin/env python3
"""Developer-only: original icon overlay and Xcursor assets (Pillow for cursors)."""
from pathlib import Path
import struct
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'icons/Fluent-Lite'
icons={
 'places': {
 'folder-desktop':'<rect x="12" y="21" width="24" height="12" rx="2" fill="#fff"/><path d="M18 36h12m-6-3v3" stroke="#326e9f" stroke-width="2"/>',
 'folder-publicshare':'<circle cx="19" cy="25" r="3" fill="#fff"/><circle cx="29" cy="25" r="3" fill="#fff"/><path d="M13 34q6-12 12 0m-2 0q6-12 12 0" fill="#fff"/>',
 'folder-templates':'<path d="M17 21h14v15H17z" fill="#fff"/><path d="M20 25h8m-8 4h8m-8 4h5" stroke="#4987aa"/>',
 'network-workgroup':'<rect x="5" y="7" width="26" height="19" rx="3" fill="#3277b5"/><rect x="17" y="21" width="26" height="19" rx="3" fill="#67b8e8"/><path d="M24 43h12" stroke="#3277b5" stroke-width="3"/>',
 'user-trash':'<path d="M11 14h26l-3 27H14z" fill="#c5d9e8" stroke="#6f8a9b"/><path d="M8 12h32M18 8h12" stroke="#6f8a9b" stroke-width="3" stroke-linecap="round"/>',
 'user-trash-full':'<path d="M11 14h26l-3 27H14z" fill="#c5d9e8" stroke="#6f8a9b"/><path d="M8 12h32M18 8h12" stroke="#6f8a9b" stroke-width="3"/><path d="m18 22 12 12m0-12L18 34" stroke="#397ca7" stroke-width="3"/>'},
 'apps':{
 'system-file-manager':'FOLDER', 'utilities-terminal':'<rect x="4" y="8" width="40" height="32" rx="5" fill="#20252e"/><path d="m12 17 8 7-8 7m12 0h11" stroke="#f2f5f8" stroke-width="3" fill="none" stroke-linecap="round"/>',
 'web-browser':'<circle cx="24" cy="24" r="19" fill="#1689dc"/><path d="M7 28C5 9 34 0 41 20c-12-7-26 0-23 11 4 10 16 10 22 1-7 15-29 16-33-4z" fill="#3dc5ae"/><path d="M13 31c6 6 15 8 24 2" stroke="#b8f4f5" stroke-width="2" fill="none"/>',
 'system-search':'<circle cx="20" cy="20" r="12" fill="#d8ebfa" stroke="#2378b7" stroke-width="4"/><path d="m29 29 11 11" stroke="#2378b7" stroke-width="5" stroke-linecap="round"/>',
 'preferences-system':'<path d="M20 4h8l2 6 5 3 6-1 4 7-4 5 0 5 4 5-4 7-6-1-5 3-2 5h-8l-2-5-5-3-6 1-4-7 4-5v-5l-4-5 4-7 6 1 5-3z" fill="#7d93a7"/><circle cx="24" cy="25" r="9" fill="#f4f8fb" stroke="#526d83" stroke-width="2"/>',
 'accessories-text-editor':'<rect x="8" y="5" width="32" height="38" rx="4" fill="#f7fbff" stroke="#83a5be"/><path d="M15 15h18m-18 6h18m-18 6h18m-18 6h12" stroke="#397da9" stroke-width="2"/>',
 'accessories-calculator':'<rect x="9" y="3" width="30" height="42" rx="4" fill="#405c75"/><rect x="13" y="7" width="22" height="10" rx="2" fill="#e0f4fe"/><path d="M14 24h5m5 0h5m5 0h1m-21 7h5m5 0h5m5 0h1m-21 7h5m5 0h11" stroke="#fff" stroke-width="3" stroke-linecap="round"/>',
 'help-browser':'<circle cx="24" cy="24" r="19" fill="#258bd1"/><path d="M17 17q0-8 8-8t8 8q0 5-9 9v4" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="24" cy="36" r="2.5" fill="#fff"/>'},
 'devices':{
 'drive-harddisk':'<rect x="5" y="9" width="38" height="30" rx="5" fill="#c2d2df" stroke="#6e879b"/><circle cx="24" cy="23" r="10" fill="#edf4f8" stroke="#7793a9"/><circle cx="24" cy="23" r="3" fill="#5f778b"/><circle cx="36" cy="34" r="2" fill="#1989dc"/>',
 'drive-removable-media':'<rect x="14" y="16" width="20" height="27" rx="4" fill="#6e93b4"/><path d="M18 16V5h12v11" fill="#c7d9e8" stroke="#7394ad"/><path d="M21 7v5m6-5v5" stroke="#526a7d"/>',
 'computer':'<rect x="3" y="6" width="42" height="29" rx="4" fill="#4f718c"/><rect x="7" y="10" width="34" height="21" rx="2" fill="#97d5f3"/><path d="M24 35v7m-10 0h20" stroke="#4f718c" stroke-width="4" stroke-linecap="round"/>'},
 'mimetypes':{}, 'actions':{
 'go-home':'<path d="m5 23 19-17 19 17h-5v18H10V23z" fill="#79b9e3" stroke="#397ca7" stroke-width="2"/><path d="M19 41V28h10v13" fill="#fff"/>',
 'edit-find':'<circle cx="20" cy="20" r="12" fill="#d8ebfa" stroke="#2378b7" stroke-width="4"/><path d="m29 29 11 11" stroke="#2378b7" stroke-width="5" stroke-linecap="round"/>'}}
folder=(D/'scalable/places/folder.svg').read_text().split('viewBox="0 0 48 48">',1)[1].split('</svg>')[0]
for name,label,color in [('text-x-generic','TXT','#4987aa'),('application-pdf','PDF','#c42b1c'),('application-zip','ZIP','#d59624'),('image-x-generic','IMG','#198b8c'),('audio-x-generic','AUD','#7167c9'),('video-x-generic','VID','#387cc4'),('application-x-executable','APP','#397ca7')]:
    icons['mimetypes'][name]=f'<path d="M9 4h20l10 10v30H9z" fill="#f5faff" stroke="#84a5bc"/><path d="M29 4v11h10" fill="#c0d9eb"/><rect x="9" y="23" width="30" height="14" rx="2" fill="{color}"/><text x="24" y="33" font-family="sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="white">{label}</text>'
for sub,entries in icons.items():
    (D/'scalable'/sub).mkdir(parents=True,exist_ok=True)
    for name,body in entries.items():
        if body=='FOLDER': body=folder
        elif name.startswith('folder-'): body=folder+body
        (D/'scalable'/sub/f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">{body}</svg>\n')
for alias,target in {'org.xfce.thunar':'system-file-manager','Thunar':'system-file-manager','thunar':'system-file-manager','org.xfce.terminal':'utilities-terminal','org.xfce.xfce4-appfinder':'system-search','org.xfce.settings.manager':'preferences-system'}.items():
    (D/'scalable/apps'/f'{alias}.svg').write_bytes((D/'scalable/apps'/f'{target}.svg').read_bytes())
contexts={'places':'Places','actions':'Actions','apps':'Applications','devices':'Devices','mimetypes':'MimeTypes'}
(D/'index.theme').write_text('[Icon Theme]\nName=Fluent-Lite\nComment=Original Fluent-inspired icon overlay; native fallback\nInherits=Adwaita,hicolor\nDirectories='+','.join('scalable/'+s for s in contexts)+'\n'+''.join(f'\n[scalable/{s}]\nSize=48\nType=Scalable\nMinSize=16\nMaxSize=512\nContext={ctx}\n' for s,ctx in contexts.items()))
# Xcursor format: file header, TOC entries, image headers, premultiplied ARGB pixels.
C=ROOT/'icons/Fluent-Lite-Cursors'; (C/'cursors').mkdir(parents=True,exist_ok=True)
(C/'index.theme').write_text('[Icon Theme]\nName=Fluent-Lite-Cursors\nComment=Original light pointer set with native fallback\nInherits=Adwaita\n')
SIZES=(24,32,48,64)
def draw_cursor(kind,size):
    # 32-unit design, supersampled to soften edges; hotspots specified in design units.
    f=size/32*4; im=Image.new('RGBA',(size*4,size*4)); d=ImageDraw.Draw(im)
    def points(p): return [(round(x*f),round(y*f)) for x,y in p]
    def poly(p,fill='white'): d.polygon(points(p),fill=fill);d.line(points(p+[p[0]]),fill='#202020',width=max(1,round(1.25*f)),joint='curve')
    def line(p,col,w):d.line(points(p),fill=col,width=max(1,round(w*f)),joint='curve')
    hot=(16,16)
    if kind in ('left_ptr','progress'):
        poly([(3,2),(3,25),(9,19),(14,29),(19,26),(14,17),(23,17)]);hot=(3,2)
        if kind=='progress': d.ellipse((round(20*f),round(18*f),round(30*f),round(28*f)),fill='#1689dc',outline='#202020',width=max(1,round(f)))
    elif kind=='hand2':
        poly([(9,17),(9,5),(11,3),(14,5),(14,14),(16,11),(19,12),(20,15),(22,13),(25,15),(26,19),(24,27),(11,27),(5,19),(6,16)]);hot=(11,4)
    elif kind in ('xterm','crosshair'):
        segs=[[(10,4),(22,4)],[(16,4),(16,28)],[(10,28),(22,28)]] if kind=='xterm' else [[(16,3),(16,29)],[(3,16),(29,16)]]
        for p in segs: line(p,'#202020',4);line(p,'white',2)
    elif kind in ('sb_h_double_arrow','sb_v_double_arrow','fd_double_arrow','bd_double_arrow','fleur'):
        shape=[(2,16),(9,9),(9,14),(23,14),(23,9),(30,16),(23,23),(23,18),(9,18),(9,23)]
        import math
        angle={'sb_h_double_arrow':0,'sb_v_double_arrow':90,'fd_double_arrow':45,'bd_double_arrow':-45,'fleur':0}[kind]
        def rot(p,a):
            a=math.radians(a); return [(16+(x-16)*math.cos(a)-(y-16)*math.sin(a),16+(x-16)*math.sin(a)+(y-16)*math.cos(a)) for x,y in p]
        poly(rot(shape,angle))
        if kind=='fleur':poly(rot(shape,90))
    elif kind=='watch':
        d.ellipse((round(5*f),round(5*f),round(27*f),round(27*f)),fill='white',outline='#202020',width=max(1,round(1.5*f)));line([(16,8),(16,16),(22,19)],'#1689dc',2.5)
    elif kind=='not-allowed':
        d.ellipse((round(5*f),round(5*f),round(27*f),round(27*f)),fill='white',outline='#c42b1c',width=max(1,round(3*f)));line([(9,9),(23,23)],'#c42b1c',3)
    im=im.resize((size,size),Image.Resampling.LANCZOS)
    pix=b''.join(struct.pack('<I',(a<<24)|((r*a//255)<<16)|((g*a//255)<<8)|(b*a//255)) for r,g,b,a in im.getdata())
    return struct.pack('<9I',36,0xfffd0002,size,1,size,size,round(hot[0]*size/32),round(hot[1]*size/32),0)+pix
kinds=('left_ptr','progress','hand2','xterm','crosshair','sb_h_double_arrow','sb_v_double_arrow','fd_double_arrow','bd_double_arrow','fleur','watch','not-allowed')
for k in kinds:
    chunks=[draw_cursor(k,s) for s in SIZES]; off=16+12*len(chunks); toc=b''
    for s,ch in zip(SIZES,chunks):toc+=struct.pack('<3I',0xfffd0002,s,off);off+=len(ch)
    (C/'cursors'/k).write_bytes(b'Xcur'+struct.pack('<3I',16,0x10000,len(chunks))+toc+b''.join(chunks))
aliases={'default':'left_ptr','arrow':'left_ptr','top_left_arrow':'left_ptr','pointer':'hand2','hand1':'hand2','text':'xterm','ibeam':'xterm','cross':'crosshair','wait':'watch','left_ptr_watch':'progress','move':'fleur','all-scroll':'fleur','size_all':'fleur','ew-resize':'sb_h_double_arrow','col-resize':'sb_h_double_arrow','size_hor':'sb_h_double_arrow','ns-resize':'sb_v_double_arrow','row-resize':'sb_v_double_arrow','size_ver':'sb_v_double_arrow','nwse-resize':'fd_double_arrow','nesw-resize':'bd_double_arrow','size_fdiag':'fd_double_arrow','size_bdiag':'bd_double_arrow','forbidden':'not-allowed','no-drop':'not-allowed','crossed_circle':'not-allowed','top_side':'sb_v_double_arrow','bottom_side':'sb_v_double_arrow','left_side':'sb_h_double_arrow','right_side':'sb_h_double_arrow','top_left_corner':'fd_double_arrow','bottom_right_corner':'fd_double_arrow','top_right_corner':'bd_double_arrow','bottom_left_corner':'bd_double_arrow'}
for a,t in aliases.items(): (C/'cursors'/a).write_bytes((C/'cursors'/t).read_bytes())
