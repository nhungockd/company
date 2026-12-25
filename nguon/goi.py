# python3 goi.py khoa <thư mục> <file.bin>  |  python3 goi.py mo <file.bin> <thư mục>   (mã: biến GRACY_MA)
import sys,os,re,io,tarfile,hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
k=lambda s:hashlib.pbkdf2_hmac('sha256',re.sub('[^a-z0-9]','',os.environ['GRACY_MA'].lower()).encode(),s,400000,32)
if sys.argv[1]=='khoa':
    b=io.BytesIO();t=tarfile.open(fileobj=b,mode='w:xz');t.add(sys.argv[2],'.');t.close();s,iv=os.urandom(16),os.urandom(12);open(sys.argv[3],'wb').write(s+iv+AESGCM(k(s)).encrypt(iv,b.getvalue(),None))
else:
    d=open(sys.argv[2],'rb').read();tarfile.open(fileobj=io.BytesIO(AESGCM(k(d[:16])).decrypt(d[16:28],d[28:],None)),mode='r:xz').extractall(sys.argv[3],filter='data')
