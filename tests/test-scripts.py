#!/usr/bin/env python3
"""Isolated regression tests. Run as non-root; no actual XFCE settings touched."""
import os, tempfile, subprocess, pathlib, json, xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parents[1]
assert os.getuid()!=0, 'Run as a normal user, not root'
MOCK='''#!/usr/bin/env python3
import os,sys,json,pathlib
p=pathlib.Path(os.environ['MOCK_DB']); db=json.loads(p.read_text()); a=sys.argv[1:]; ch=a[a.index('-c')+1]; prefix=ch+':'
if '-l' in a:
 print('\\n'.join(k[len(prefix):] for k in sorted(db) if k.startswith(prefix))); sys.exit(0)
prop=a[a.index('-p')+1]; key=prefix+prop
if '-s' in a:
 val=a[a.index('-s')+1]
 if os.environ.get('MOCK_FAIL_KEY')==key and val==os.environ.get('MOCK_FAIL_VALUE'): sys.exit(1)
 if key not in db and '-n' not in a: sys.exit(1)
 if key in db and '-n' in a: sys.exit(1)
 db[key]=val
elif '-r' in a:
 if key not in db: sys.exit(1)
 del db[key]
else:
 if key not in db: sys.exit(1)
 print(db[key]); sys.exit(0)
p.write_text(json.dumps(db))
'''
with tempfile.TemporaryDirectory(prefix='fluent-regression-') as tmp:
 t=pathlib.Path(tmp); home=t/'home'; home.mkdir(); bin=t/'bin'; bin.mkdir(); mock=bin/'xfconf-query'; mock.write_text(MOCK); mock.chmod(0o755)
 env=os.environ.copy(); env.update(HOME=str(home),XDG_CONFIG_HOME=str(home/'config'),XDG_DATA_HOME=str(home/'data'),XDG_STATE_HOME=str(home/'state'),PATH=str(bin)+':'+env['PATH'],MOCK_DB=str(t/'db.json'))
 original={'xsettings:/Net/ThemeName':'Old theme','xfwm4:/general/theme':'Default','xsettings:/Net/IconThemeName':'Adwaita','xsettings:/Gdk/WindowScalingFactor':'2','xfce4-desktop:/backdrop/screen0/monitorHDMI-1/workspace0/last-image':'/home/demo/old background.png','xfce4-desktop:/backdrop/screen0/monitorHDMI-1/workspace0/image-style':'4','xfce4-desktop:/backdrop/screen0/monitorHDMI-1/workspace0/backdrop-cycle-enable':'true'}
 db=t/'db.json'; db.write_text(json.dumps(original))
 def run(*args,ok=True,extra=None):
  p=subprocess.run([str(ROOT/args[0]),*args[1:]],env={**env,**(extra or {})},cwd=ROOT,capture_output=True,text=True)
  assert (p.returncode==0)==ok,(args,p.returncode,p.stdout,p.stderr)
  return p
 run('install.sh','--apply','light','--desktop'); live=json.loads(db.read_text()); assert live['xsettings:/Net/ThemeName']=='Fluent-Lite-Light'; assert live['xsettings:/Gtk/CursorThemeName']=='Fluent-Lite-Cursors'; assert live['xsettings:/Gdk/WindowScalingFactor']=='1'; assert live['xfce4-desktop:/backdrop/screen0/monitorHDMI-1/workspace0/last-image'].endswith('fluent-lite-light.png')
 run('apply.sh','dark','--desktop'); assert json.loads(db.read_text())['xsettings:/Net/ThemeName']=='Fluent-Lite-Dark'; run('uninstall.sh',ok=False);run('apply.sh','--restore'); assert json.loads(db.read_text())==original
 run('apply.sh','dark','--desktop',ok=False,extra={'MOCK_FAIL_KEY':'xfwm4:/general/theme','MOCK_FAIL_VALUE':'Fluent-Lite-Dark'});assert json.loads(db.read_text())==original
 print('PASS simulated activation, switching, restoration, rollback on failure')
 # Avoid replacing a live daemon's configuration: test only skeleton staging here.
 stage=t/'root';run('install.sh','--destdir',str(stage));run('install.sh','--destdir',str(stage));run('defaults.sh','--destdir',str(stage),'dark');run('layout.sh','--destdir',str(stage));run('layout.sh','--destdir',str(stage),ok=False);run('defaults.sh','--destdir',str(stage),'light',ok=False)
 cfg=stage/'etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml';r=ET.parse(cfg/'xfce4-panel.xml');ids=[v.get('value') for v in r.findall('.//property[@name="plugin-ids"]/value')];plugins=[p.get('name').split('-')[1] for p in r.findall('.//property[@name="plugins"]/property')];assert ids==plugins
 for f in cfg.glob('*.xml'): ET.parse(f)
 f=stage/'usr/share/themes/Fluent-Lite-Light/gtk-3.0/gtk.css'; saved=f.read_bytes(); f.write_bytes(saved+b'\n/* custom edit */');run('uninstall.sh','--destdir',str(stage),ok=False);run('install.sh','--destdir',str(stage),ok=False);f.write_bytes(saved);run('uninstall.sh','--destdir',str(stage));run('uninstall.sh');print('PASS staging, repeat install, XML, conflicts, uninstall')
