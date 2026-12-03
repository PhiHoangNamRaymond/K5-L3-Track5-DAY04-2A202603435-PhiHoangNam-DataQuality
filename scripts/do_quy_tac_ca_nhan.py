"""Measure the three proposed personal-essay rules on the untouched lab data."""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from labkit import dulieu

def main():
 c=dulieu.load_db(ROOT/dulieu.CHUYEN_DI,ROOT/dulieu.THANH_TOAN)
 try:
  rules={r.code:r for r in dulieu.parse_rules((ROOT/'capstone/chat-luong/dq_rules.sql').read_text(encoding='utf-8'))}
  out={}
  for code in ['DQ-R17','DQ-R09']:
   value,error=dulieu.run_rule(c,rules[code]);assert not error,error;out[code]=value
  sql="""SELECT COUNT(*), COALESCE(SUM(CASE WHEN julianday(t.thoi_diem) IS NULL OR julianday(c.ket_thuc_luc) IS NULL
   OR (julianday(t.thoi_diem)-julianday(c.ket_thuc_luc))*24 < 0
   OR (julianday(t.thoi_diem)-julianday(c.ket_thuc_luc))*24 > 24 THEN 1 ELSE 0 END),0)
   FROM thanh_toan t JOIN chuyen_di c ON t.chuyen_id=c.chuyen_id
   WHERE t.trang_thai='thanh_cong' AND c.trang_thai='hoan_thanh'
   AND (SELECT COUNT(*) FROM chuyen_di z WHERE z.chuyen_id=t.chuyen_id)=1"""
  n,bad=c.execute(sql).fetchone()
  out['timeliness']={'scope':'Successful payments for completed trips with a unique trip reference; transaction time, not warehouse arrival time','eligible_rows':n,'violations':bad,'threshold_hours':[0,24],'pass_percent':100*(n-bad)/n if n else None,'unmeasurable_when_empty':not n}
  print(json.dumps(out,ensure_ascii=False,indent=2))
 finally:c.close()

if __name__=='__main__':main()
