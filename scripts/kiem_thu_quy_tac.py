"""Regression on isolated in-memory fixtures, never rewrites source CSVs.

Run from repo root: python scripts/kiem_thu_quy_tac.py
Exercises clean weeks, FREE100, changed IDs/dates, every rule, and JOIN duplication.
"""
from pathlib import Path
import sys, sqlite3
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from labkit import dulieu

ROOT=Path(__file__).resolve().parents[1]
RULES=dulieu.parse_rules((ROOT/'capstone/chat-luong/dq_rules.sql').read_text(encoding='utf-8'))

def fixture(month):
    c=sqlite3.connect(':memory:')
    c.executescript('''CREATE TABLE chuyen_di(chuyen_id TEXT,tai_xe_id TEXT,kenh TEXT,doi_tac_id TEXT,trang_thai TEXT,ma_khuyen_mai TEXT,dat_luc TEXT,ket_thuc_luc TEXT,gia_cuoc_vnd INTEGER,ghi_nhan_luc TEXT);
    CREATE TABLE thanh_toan(thanh_toan_id TEXT,chuyen_id TEXT,so_tien INTEGER,don_vi TEXT,trang_thai TEXT,thoi_diem TEXT);''')
    start=f'2027-{month:02}-03 08:00'; end=f'2027-{month:02}-03 09:00'; recorded=f'2027-{month:02}-03 09:10'
    c.executemany('INSERT INTO chuyen_di VALUES(?,?,?,?,?,?,?,?,?,?)',[
        (f'NEW-{month}-A','TX4321','ung_dung',None,'hoan_thanh',None,start,end,47000,recorded),
        (f'NEW-{month}-FREE','TX4322','doi_tac','REF','hoan_thanh','FREE100',start,end,0,recorded),
        (f'NEW-{month}-CANCEL',None,'doanh_nghiep',None,'huy',None,start,None,None,recorded)])
    c.executemany('INSERT INTO thanh_toan VALUES(?,?,?,?,?,?)',[
        ('PAY-A',f'NEW-{month}-A',47000,'VND','thanh_cong',end),
        ('PAY-FREE',f'NEW-{month}-FREE',0,'VND','thanh_cong',end)])
    return c,f'2027-{month:02}-04 06:00'

def counts(c,at):
    out={}
    for r in RULES:
        v,err=dulieu.run_rule(c,r,at)
        assert not err,(r.code,err)
        out[r.code]=v
    return out

mutations={
1:"UPDATE chuyen_di SET gia_cuoc_vnd=NULL WHERE rowid=1",
2:"UPDATE chuyen_di SET gia_cuoc_vnd=47 WHERE rowid=1",
3:"UPDATE chuyen_di SET trang_thai=NULL WHERE rowid=1",
4:"UPDATE chuyen_di SET trang_thai='hoan thanh' WHERE rowid=1",
5:"UPDATE chuyen_di SET tai_xe_id=NULL WHERE rowid=1",
6:"UPDATE chuyen_di SET tai_xe_id='TX4321-B' WHERE rowid=1",
7:"UPDATE chuyen_di SET kenh='Ung_Dung' WHERE rowid=1",
8:"UPDATE thanh_toan SET don_vi='nghin_VND' WHERE rowid=1",
9:"UPDATE thanh_toan SET so_tien=50000 WHERE rowid=1",
10:"INSERT INTO chuyen_di SELECT * FROM chuyen_di WHERE rowid=1",
11:"UPDATE chuyen_di SET ket_thuc_luc=dat_luc || ':00' WHERE 0", # assigned date-relative below
12:"UPDATE chuyen_di SET ghi_nhan_luc=datetime(ket_thuc_luc,'+25 hours') WHERE rowid=1",
13:"UPDATE chuyen_di SET gia_cuoc_vnd=-1 WHERE rowid=1",
14:"UPDATE chuyen_di SET ket_thuc_luc='2099-01-01 00:00' WHERE rowid=1",
15:"UPDATE chuyen_di SET ket_thuc_luc=NULL WHERE rowid=1",
16:"UPDATE chuyen_di SET ghi_nhan_luc=dat_luc WHERE rowid=1",
17:"UPDATE thanh_toan SET so_tien=NULL WHERE rowid=1",
18:"UPDATE chuyen_di SET dat_luc='2027-02-30 08:00' WHERE rowid=1"}

def main():
    n=0
    for month in (1,7,12):
        c,at=fixture(month)
        try:
            got=counts(c,at)
            assert all(x==0 for x in got.values()),got
            print(f'PASS clean month={month}: 18 rules zero; FREE100 and cancelled trip allowed')
        finally:c.close()
        for i,sql in mutations.items():
            c,at=fixture(month)
            try:
                if i==11:sql="UPDATE chuyen_di SET ket_thuc_luc=strftime('%Y-%m-%d %H:%M',dat_luc,'-1 hour') WHERE rowid=1"
                c.execute(sql)
                got=counts(c,at); want=2 if i==10 else 1
                assert got[f'DQ-R{i:02}']==want,(month,i,got)
                n+=1
            finally:c.close()
    c,at=fixture(7)
    try:
        c.execute("UPDATE thanh_toan SET so_tien=48000 WHERE rowid=1")
        assert counts(c,at)['DQ-R09']==0 # boundary is >1000, not >=1000
        c.execute("INSERT INTO chuyen_di SELECT * FROM chuyen_di WHERE rowid=1")
        c.execute("UPDATE thanh_toan SET so_tien=99999 WHERE rowid=1")
        assert counts(c,at)['DQ-R09']==0 # exclude ambiguous duplicate trip
        assert counts(c,at)['DQ-R10']==2
    finally:c.close()
    print(f'PASS {n} injected faults across 3 changed weeks; tolerance boundary and ambiguous JOIN; all read-only rule calls succeeded')

if __name__=='__main__':main()
