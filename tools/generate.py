#!/usr/bin/env python3
"""Developer-only generator. No Python needed to install the generated assets."""
from pathlib import Path
import math, struct, zlib
ROOT=Path(__file__).resolve().parents[1]
P={
 'Light':dict(bg='#f3f3f3',surface='#ffffff',fg='#202020',muted='#626262',border='#d1d1d1',hover='#e7e7e7',pressed='#dcdcdc',accent='#0067c0',onaccent='#ffffff',selected='#dbeafe',inactive='#f0f0f0'),
 'Dark':dict(bg='#202020',surface='#2b2b2b',fg='#f5f5f5',muted='#a6a6a6',border='#484848',hover='#383838',pressed='#454545',accent='#60cdff',onaccent='#10232e',selected='#22465b',inactive='#272727')}
COMMON='''
@define-color theme_bg_color {bg};
@define-color theme_fg_color {fg};
@define-color theme_base_color {surface};
@define-color theme_text_color {fg};
@define-color theme_selected_bg_color {accent};
@define-color theme_selected_fg_color {onaccent};
@define-color theme_unfocused_bg_color {bg};
@define-color theme_unfocused_fg_color {fg};
@define-color theme_unfocused_base_color {surface};
@define-color theme_unfocused_text_color {fg};
@define-color theme_unfocused_selected_bg_color {selected};
@define-color theme_unfocused_selected_fg_color {fg};
@define-color borders {border};
@define-color unfocused_borders {border};
@define-color accent_color {accent};
@define-color accent_bg_color {accent};
@define-color accent_fg_color {onaccent};
window, dialog, .background {{ background-color: {bg}; color: {fg}; }}
headerbar, .titlebar {{ background-image: none; background-color: {bg}; color: {fg}; border-color: {border}; box-shadow: none; }}
button {{ background-image: none; background-color: {surface}; color: {fg}; border: 1px solid {border}; border-radius: 5px; box-shadow: none; text-shadow: none; }}
button:hover {{ background-color: {hover}; }}
button:active, button:checked {{ background-color: {pressed}; }}
button.flat {{ background-color: transparent; border-color: transparent; }}
button.flat:hover {{ background-color: {hover}; }}
button.suggested-action {{ background-color: {accent}; color: {onaccent}; border-color: {accent}; }}
button.suggested-action:hover {{ background-color: shade({accent}, 0.90); }}
button.destructive-action {{ background-color: #c42b1c; color: white; border-color: #c42b1c; }}
button.destructive-action:hover {{ background-color: #a4261a; }}
button:disabled {{ color: {muted}; opacity: 0.65; }}
entry {{ background-image: none; background-color: {surface}; color: {fg}; border: 1px solid {border}; border-bottom: 2px solid {muted}; border-radius: 5px; box-shadow: none; }}
entry:focus {{ border-bottom-color: {accent}; }}
entry selection, textview text selection {{ background-color: {accent}; color: {onaccent}; }}
textview text, .view {{ background-color: {surface}; color: {fg}; }}
.view:selected, row:selected {{ background-color: {accent}; color: {onaccent}; }}
row:hover {{ background-color: {hover}; }}
row:selected:hover {{ background-color: {accent}; color: {onaccent}; }}
notebook header {{ background-color: {bg}; }}
notebook tab:checked {{ background-color: {surface}; box-shadow: inset 0 -2px {accent}; }}
separator {{ background-color: {border}; }}
scrollbar slider {{ background-color: {muted}; border-radius: 9px; min-width: 5px; min-height: 5px; }}
progressbar progress, scale highlight {{ background-color: {accent}; background-image: none; }}
switch:checked {{ background-color: {accent}; }}
check:checked, radio:checked {{ background-color: {accent}; color: {onaccent}; border-color: {accent}; }}
tooltip {{ background-color: {surface}; color: {fg}; border: 1px solid {border}; border-radius: 5px; }}
popover {{ color: {fg}; }}
'''
GTK3='''
menu, .menu, popover.background {{ background-color: {surface}; color: {fg}; border: 1px solid {border}; border-radius: 7px; padding: 4px; }}
menuitem {{ padding: 6px 10px; border-radius: 4px; }}
menuitem:hover {{ background-color: {hover}; color: {fg}; }}
menuitem:disabled {{ color: {muted}; }}
.xfce4-panel, .xfce4-panel.background {{ background-image: none; background-color: {bg}; color: {fg}; }}
.xfce4-panel button {{ background-image: none; background-color: transparent; border-color: transparent; border-radius: 5px; color: {fg}; padding: 3px; }}
.xfce4-panel button:hover {{ background-color: {hover}; }}
.xfce4-panel button:checked {{ background-color: {selected}; box-shadow: inset 0 -2px {accent}; }}
.xfce4-panel button:focus {{ outline-color: {accent}; }}
.xfce4-panel .tasklist button {{ padding: 3px 8px; }}
#whiskermenu-window {{ background-color: {surface}; color: {fg}; border: 1px solid {border}; }}
#whiskermenu-window treeview {{ background-color: {surface}; color: {fg}; }}
#whiskermenu-window treeview:selected {{ background-color: {accent}; color: {onaccent}; }}
.thunar .sidebar, .thunar .sidebar .view {{ background-color: {bg}; color: {fg}; }}
.thunar .sidebar .view:selected {{ background-color: {accent}; color: {onaccent}; }}
'''
GTK4='''
popover contents {{ background-color: {surface}; color: {fg}; border: 1px solid {border}; border-radius: 7px; padding: 4px; }}
'''
def xpm(path, rows, colors):
    w=len(rows[0]); h=len(rows)
    assert all(len(r)==w for r in rows)
    lines=[f'{w} {h} {len(colors)} 1']+[f'{k} c {v}' for k,v in colors.items()]+[''.join(r) for r in rows]
    path.write_text('/* XPM */\nstatic char * image[] = {\n'+',\n'.join('"'+r+'"' for r in lines)+'\n};\n')
def frame(d,p):
    H=32
    for state in ('active','inactive'):
        bg=p['bg'] if state=='active' else p['inactive']; fg=p['fg'] if state=='active' else p['muted']
        c={'b':bg,'e':p['border']}
        for i in range(1,6): xpm(d/f'title-{i}-{state}.xpm',['e']+['b']*(H-1),c)
        for side in ('left','right'):
            r=['eee']+['ebb' if side=='left' else 'bbe']*(H-1)
            xpm(d/f'top-{side}-{state}.xpm',r,c)
            xpm(d/f'{side}-{state}.xpm',['ebb' if side=='left' else 'bbe'],c)
            xpm(d/f'bottom-{side}-{state}.xpm',['ebb' if side=='left' else 'bbe']*2+['eee'],c)
        xpm(d/f'bottom-{state}.xpm',['b','b','e'],c)
    for state in ('active','inactive','prelight','pressed'):
        for name in ('close','hide','maximize','maximize-toggled','menu','shade','shade-toggled','stick','stick-toggled'):
            bg=p['inactive'] if state=='inactive' else p['bg']; fg=p['muted'] if state=='inactive' else p['fg']
            if state in ('prelight','pressed'):
                bg=p['hover'] if state=='prelight' else p['pressed']
                if name=='close': bg='#c42b1c'; fg='#ffffff'
            w=44 if name in ('close','hide','maximize','maximize-toggled') else 28
            a=[list('b'*w) for _ in range(H)]; a[0]=list('e'*w)
            cx=w//2; cy=H//2
            def dot(x,y): a[cy+y][cx+x]='f'
            def line(x1,y1,x2,y2):
                n=max(abs(x2-x1),abs(y2-y1),1)
                for t in range(n+1): dot(round(x1+(x2-x1)*t/n),round(y1+(y2-y1)*t/n))
            def rect(x,y,X,Y):
                line(x,y,X,y);line(x,Y,X,Y);line(x,y,x,Y);line(X,y,X,Y)
            if name=='close': line(-5,-5,5,5);line(-5,5,5,-5)
            elif name=='hide': line(-5,3,5,3)
            elif name=='maximize': rect(-5,-5,5,5)
            elif name=='maximize-toggled': rect(-5,-3,3,5);line(-2,-6,6,-6);line(6,-6,6,2);line(4,2,6,2)
            elif name=='menu':
                for y in (-4,0,4): line(-5,y,5,y)
            elif name.startswith('shade'):
                sign=-1 if name=='shade' else 1;line(-4,0,0,4*sign);line(0,4*sign,4,0)
            else: rect(-3,-5,3,0);line(0,0,0,5)
            xpm(d/f'{name}-{state}.xpm',a,{'b':bg,'f':fg,'e':p['border']})
    (d/'themerc').write_text(f'''active_text_color={p['fg']}\ninactive_text_color={p['muted']}\ntitle_shadow_active=false\ntitle_shadow_inactive=false\ntitle_horizontal_offset=8\ntitle_vertical_offset_active=0\ntitle_vertical_offset_inactive=0\ntitle_alignment=left\nbutton_offset=0\nbutton_spacing=0\nbutton_layout=O|HMC\nfull_width_title=true\n''')
for variant,p in P.items():
    name='Fluent-Lite-'+variant; d=ROOT/'themes'/name
    for v in ('gtk-3.0','gtk-4.0','xfwm4'): (d/v).mkdir(parents=True,exist_ok=True)
    for v,extra in [('gtk-3.0',GTK3),('gtk-4.0',GTK4)]:
        dark=variant=='Dark'
        # GTK3 explicitly uses its embedded base. GTK4 starts with its own default provider.
        imp='@import url("resource:///org/gtk/libgtk/theme/Adwaita/gtk-contained'+('-dark' if dark else '')+'.css");\n' if v=='gtk-3.0' else ''
        css=imp+(COMMON+extra).format(**p)
        for file in ('gtk.css','gtk-dark.css'): (d/v/file).write_text(css)
    (d/'index.theme').write_text(f'[Desktop Entry]\nType=X-GNOME-Metatheme\nName={name}\nComment=Native Fluent-inspired XFCE theme\n[X-GNOME-Metatheme]\nGtkTheme={name}\nMetacityTheme={name}\nIconTheme=Fluent-Lite\n')
    frame(d/'xfwm4',p)
# Small original icon overlay; inherited native icons remain available.
d=ROOT/'icons'/'Fluent-Lite';
for sub in ('places','actions'): (d/'scalable'/sub).mkdir(parents=True,exist_ok=True)
(d/'index.theme').write_text('[Icon Theme]\nName=Fluent-Lite\nComment=Small original icon overlay\nInherits=Adwaita,hicolor\nDirectories=scalable/places,scalable/actions\n\n[scalable/places]\nSize=48\nType=Scalable\nMinSize=16\nMaxSize=512\nContext=Places\n\n[scalable/actions]\nSize=48\nType=Scalable\nMinSize=16\nMaxSize=512\nContext=Actions\n')
def svg(sub,name,body): (d/'scalable'/sub/f'{name}.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'+body+'</svg>\n')
folder='<path fill="#d69d24" d="M4 11a3 3 0 0 1 3-3h12l5 6h17a3 3 0 0 1 3 3v23H4z"/><rect x="4" y="17" width="40" height="23" rx="3" fill="#ffd36b"/><path d="M7 19h34" stroke="#ffe5a1" stroke-width="2"/>'
svg('places','folder',folder)
for name,glyph in {'folder-documents':'<path d="M18 21h12v13H18z" fill="#fff"/><path d="M20 25h8m-8 3h8m-8 3h6" stroke="#587b97"/>','folder-download':'<path d="M24 21v11m-5-5 5 5 5-5" fill="none" stroke="#1267a5" stroke-width="2.5"/>','folder-pictures':'<rect x="17" y="22" width="14" height="11" rx="1" fill="#fff"/><path d="m18 31 5-5 3 3 2-2 2 4" fill="#398cb3"/>','folder-music':'<path d="M22 31V22l8-2v9" stroke="#1267a5" stroke-width="2" fill="none"/><ellipse cx="19" cy="32" rx="4" ry="3" fill="#1267a5"/><ellipse cx="27" cy="30" rx="4" ry="3" fill="#1267a5"/>','folder-videos':'<rect x="17" y="22" width="14" height="11" rx="2" fill="#fff"/><path d="m22 24 6 3.5-6 3.5z" fill="#1267a5"/>','user-home':'<path d="m16 26 8-7 8 7v9H16z" fill="#fff"/><path d="M22 29h4v6h-4z" fill="#1267a5"/>'}.items(): svg('places',name,folder+glyph)
svg('actions','fluent-lite-start','<rect x="6" y="6" width="16" height="16" rx="3" fill="#1689dc"/><rect x="26" y="6" width="16" height="16" rx="3" fill="#50b5f5"/><rect x="6" y="26" width="16" height="16" rx="3" fill="#50b5f5"/><rect x="26" y="26" width="16" height="16" rx="3" fill="#1689dc"/>')
# Original abstract blue wallpapers, PNG written using standard library only.
def png(path,dark):
    w,h=1920,1080; raw=bytearray()
    for y in range(h):
        raw.append(0); Y=y/h
        for x in range(w):
            X=x/w; curve=0.48+0.19*math.sin(X*4.4-0.7); ridge=math.exp(-((Y-curve)/0.13)**2); glow=math.exp(-(((X-0.64)/0.42)**2+((Y-0.44)/0.55)**2)); wave=(0.5+0.5*math.sin(18*(Y-curve)))*ridge
            base=(10,23,43) if dark else (30,78,140); c=[min(255,int(a+b*glow+k*wave)) for a,b,k in zip(base,(15,39,72) if dark else (55,85,95),(17,49,85) if dark else (42,69,75))];raw.extend(c)
    def chunk(t,b): return struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b)&0xffffffff)
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b''))
for v in P: png(ROOT/'wallpapers'/f'fluent-lite-{v.lower()}.png',v=='Dark')
