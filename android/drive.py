import subprocess,sys,time,re,os,zipfile,xml.etree.ElementTree as ET
api=34 if sys.argv[1]=='arm' else int(sys.argv[1]);P='com.nexorallc.unzipo';log=open('out/log.txt','w')
def sh(*a,b=False,t=60):
    try: r=subprocess.run(['adb',*a],capture_output=True,timeout=t)
    except Exception as e: return b'' if b else str(e)
    return r.stdout if b else (r.stdout+r.stderr).decode(errors='replace')
def say(*a): print(*a,flush=True); print(*a,file=log,flush=True)
def shot(n): open(f'out/{n}.png','wb').write(sh('exec-out','screencap','-p',b=True))
def nodes():
    sh('shell','uiautomator','dump','/sdcard/w.xml'); x=sh('shell','cat','/sdcard/w.xml')
    try: return list(ET.fromstring(x[x.index('<?xml'):]).iter('node'))
    except Exception: return []
def tap(txt,wait=2):
    for _ in range(4):
        N=nodes(); ex=[n for n in N if txt in (n.get('text'),n.get('content-desc'))]
        for n in ex[::-1] or N:
            s=(n.get('text') or '')+'|'+(n.get('content-desc') or '')
            if txt.lower() in s.lower():
                a=list(map(int,re.findall(r'\d+',n.get('bounds'))))
                if a[2]>a[0] and a[3]>a[1]:
                    sh('shell','input','tap',str((a[0]+a[2])//2),str((a[1]+a[3])//2)); time.sleep(wait); say('tap',txt,a); return True
        time.sleep(1)
    say('NOT FOUND',txt,[n.get('text') for n in nodes() if n.get('text')][:40]); return False
os.makedirs('s/Holiday Photos',exist_ok=True)
for i in range(6): open(f's/Holiday Photos/note {i}.txt','w').write('Unzipo '*4000)
with zipfile.ZipFile('s/Holiday Photos.zip','w',zipfile.ZIP_DEFLATED) as z:
    for i in range(6): z.write(f's/Holiday Photos/note {i}.txt',f'Holiday Photos/note {i}.txt')
sh('shell','settings','put','global','hide_error_dialogs','1'); 
for _ in range(40):
    if sh('shell','ls','-d','/sdcard/Download').strip()=='/sdcard/Download': break
    time.sleep(3)
say(sh('push','s/Holiday Photos.zip','/sdcard/Download/Holiday Photos.zip')); sh('shell','input','keyevent','82') 
say(sh('install','-r','android/u.apk',t=200)); sh('logcat','-c')
sh('shell','am','start','-n',P+'/.MainActivity'); time.sleep(12); shot('a1-first')
sh('shell','settings','put','system','screen_off_timeout','1800000')
if api>=30: say(sh('shell','appops','set',P,'MANAGE_EXTERNAL_STORAGE','allow'))
sh('shell','pm','grant',P,'android.permission.POST_NOTIFICATIONS')
sh('shell','am','force-stop',P); time.sleep(1); sh('shell','am','start','-n',P+'/.MainActivity'); time.sleep(9); shot('a2-home')
say('ps',sh('shell','ps','-A','-o','NAME,ARGS').count('unzipo'))
tap('My Files'); shot('a3-files'); tap('Download'); shot('a4-download'); time.sleep(2); tap('Holiday Photos.zip',5); shot('a5-archive')
tap('Extract All',5); shot('a6-extract'); say(sh('shell','ls','-R','/sdcard/Download'))
sh('shell','input','keyevent','4'); time.sleep(2); shot('a7-back'); tap('Tools'); shot('a8-tools'); tap('Activity'); shot('a9-activity')
tap('Home'); tap('Light Or Dark'); time.sleep(1); shot('b1-theme'); tap('Compress',3); shot('b2-pick')
sh('shell','input','keyevent','4'); time.sleep(2); tap('Tools'); 
for _ in range(6): sh('shell','input','swipe','540','1700','540','400','200')
time.sleep(1); tap('Settings',2)
for _ in range(6): sh('shell','input','swipe','540','1700','540','400','200')
time.sleep(1); shot('c1-settings')
tap('Home')
# demo film for the foreground service: a long extraction, with the progress note, from outside the app
sh('shell','mkdir -p /sdcard/Download/Films; cd /sdcard/Download/Films; for i in 1 2 3 4 5 6; do dd if=/dev/urandom of=Clip$i.mp4 bs=1048576 count=90 2>/dev/null; done',t=200)
v=subprocess.Popen(['adb','shell','screenrecord','--time-limit','100','--bit-rate','3000000','/sdcard/v.mp4']); time.sleep(2)
tap('My Files',2); tap('Download',2); tap('Select',1); shot('d0'); 
c=[n for n in nodes() if 'Films' in (n.get('text') or '')]; say([x.get('bounds') for x in c])
v.terminate(); 
open('out/logcat.txt','w').write(sh('logcat','-d','-v','brief')[-200000:])
