"""Isolated causal experiment against original SQL, not a claim about real CaseCo logs."""
from pathlib import Path
import sqlite3,json,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from labkit.dulieu import run_pipeline,parse_rules,run_rule

def experiment(amount,unit):
 c=sqlite3.connect(':memory:')
 try:
  c.executescript('''CREATE TABLE chuyen_di(chuyen_id TEXT,tai_xe_id TEXT,kenh TEXT,doi_tac_id TEXT,dat_luc TEXT,ket_thuc_luc TEXT,gia_cuoc_vnd INTEGER,trang_thai TEXT);
  CREATE TABLE thanh_toan(thanh_toan_id TEXT,chuyen_id TEXT,so_tien INTEGER,don_vi TEXT,thoi_diem TEXT,trang_thai TEXT);''')
  c.execute('INSERT INTO chuyen_di VALUES(?,?,?,?,?,?,?,?)',('TEST-CAUSAL','TX9999','ung_dung',None,'2027-01-01 08:00','2027-01-01 08:30',47000,'hoan_thanh'))
  c.execute('INSERT INTO thanh_toan VALUES(?,?,?,?,?,?)',('PAY-CAUSAL','TEST-CAUSAL',amount,unit,'2027-01-01 08:30','thanh_cong'))
  files=run_pipeline(c,ROOT/'du-lieu/sql')
  revenue=c.execute('SELECT doanh_thu_vnd FROM doanh_thu_theo_kenh').fetchone()[0]
  rule=next(r for r in parse_rules((ROOT/'capstone/chat-luong/dq_rules.sql').read_text(encoding='utf-8')) if r.code=='DQ-R08')
  violations,error=run_rule(c,rule);assert not error,error
  return {'amount':amount,'unit':unit,'revenue_vnd':revenue,'R08_violations':violations,'pipeline_steps':files}
 finally:c.close()

def main():
 clean=experiment(47000,'VND');changed=experiment(47,'nghin_VND')
 assert clean['revenue_vnd']==47000 and clean['R08_violations']==0
 assert changed['revenue_vnd']==47 and changed['R08_violations']==1
 print(json.dumps({'scope':'Synthetic controlled experiment in memory; original SQL unchanged. Same 47000 VND economic value represented using different units.','clean':clean,'unit_changed':changed,'conclusion':'Original pipeline succeeds but sums unlike units without a guard. R08 detects the changed unit; enforcing the proposed gate before publication prevents release.'},ensure_ascii=False,indent=2))
 print('PASS original pipeline unit-change mechanism and proposed R08 guard')

if __name__=='__main__':main()
