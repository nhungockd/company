# python3 dong.py <index.html> <thư mục site>  (mã đọc từ biến môi trường GRACY_MA)
import sys,os,json,gzip,hashlib,base64,re,glob
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
src,site=sys.argv[1:3];ma=re.sub('[^a-z0-9]','',os.environ['GRACY_MA'].lower());vp=site+'/v.json'
old=json.load(open(vp)) if os.path.exists(vp) else {};salt=base64.b64decode(old['salt']) if old else os.urandom(16);it=400000
key=hashlib.pbkdf2_hmac('sha256',ma.encode(),salt,it,32);d=open(src,'rb').read();v=hashlib.sha256(d).hexdigest()[:10]
if old.get('v')==v:print('không đổi',v);sys.exit()
if old:  # mã sai thì dừng, tránh khoá máy đang dùng
    x=open(f"{site}/{old['file']}",'rb').read();AESGCM(key).decrypt(x[:12],x[12:],None)
iv=os.urandom(12);f=f'app-{v}.bin';[os.remove(x) for x in sorted(glob.glob(site+'/app-*.bin'),key=os.path.getmtime)[:-2]];open(f'{site}/{f}','wb').write(iv+AESGCM(key).encrypt(iv,gzip.compress(d,9,mtime=0),None))
json.dump({'v':v,'file':f,'salt':base64.b64encode(salt).decode(),'iter':it},open(vp,'w'));print('bản',v,os.path.getsize(f'{site}/{f}')//1024,'KB')
