"""Exercise exact FREE100 exception, completion scope and timestamp date parameter."""
import sqlite3
SQL="""SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai='hoan_thanh'
AND date(ket_thuc_luc)=date(:ngay_trich)
AND (gia_cuoc_vnd IS NULL OR gia_cuoc_vnd<0
OR (gia_cuoc_vnd=0 AND COALESCE(ma_khuyen_mai,'')<>'FREE100'))"""
def main():
 c=sqlite3.connect(':memory:')
 c.execute('CREATE TABLE chuyen_di(trang_thai TEXT,ket_thuc_luc TEXT,gia_cuoc_vnd INTEGER,ma_khuyen_mai TEXT)')
 cases=[('hoan_thanh',0,'FREE100',0),('hoan_thanh',-1,'FREE100',1),('hoan_thanh',None,'FREE100',1),('hoan_thanh',0,None,1),('hoan_thanh',47000,None,0),('huy',0,None,0)]
 try:
  for status,price,promo,want in cases:
   c.execute('DELETE FROM chuyen_di')
   c.execute('INSERT INTO chuyen_di VALUES(?,?,?,?)',(status,'2027-04-01 09:00',price,promo))
   actual=c.execute(SQL,{'ngay_trich':'2027-04-01 06:00'}).fetchone()[0]
   assert actual==want,(status,price,promo,actual,want)
  print('PASS 6 FREE100 boundary cases: free ride allowed; negative/NULL FREE100 detected; zero without promo detected; positive fare allowed; cancelled ride excluded; timestamp parameter accepted.')
 finally:c.close()
if __name__=='__main__':main()
