-- Codex; chính sách lab đề xuất, không sửa CSV nguồn.

-- DQ-R01 | Đầy đủ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND gia_cuoc_vnd IS NULL;

-- DQ-R02 | Chính xác | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di WHERE gia_cuoc_vnd > 0 AND gia_cuoc_vnd < 5000;

-- DQ-R03 | Đầy đủ | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai IS NULL OR TRIM(trang_thai)='';

-- DQ-R04 | Nhất quán | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai IS NOT NULL AND TRIM(trang_thai)<>'' AND trang_thai NOT IN ('hoan_thanh','huy');

-- DQ-R05 | Đầy đủ | chuyen_di.tai_xe_id
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (tai_xe_id IS NULL OR TRIM(tai_xe_id)='');

-- DQ-R06 | Hợp lệ | chuyen_di.tai_xe_id
SELECT COUNT(*) FROM chuyen_di WHERE tai_xe_id IS NOT NULL AND TRIM(tai_xe_id)<>'' AND (length(tai_xe_id)<>6 OR tai_xe_id NOT GLOB 'TX[0-9][0-9][0-9][0-9]');

-- DQ-R07 | Nhất quán | chuyen_di.kenh
SELECT COUNT(*) FROM chuyen_di WHERE kenh IS NULL OR kenh NOT IN ('ung_dung','doi_tac','doanh_nghiep');

-- DQ-R08 | Hợp lệ | thanh_toan.don_vi
SELECT COUNT(*) FROM thanh_toan WHERE don_vi IS NULL OR don_vi<>'VND';

-- DQ-R09 | Nhất quán | thanh_toan.so_tien
SELECT COUNT(*) FROM thanh_toan t JOIN chuyen_di c ON c.chuyen_id=t.chuyen_id WHERE t.trang_thai='thanh_cong' AND t.don_vi='VND' AND c.gia_cuoc_vnd>=5000 AND typeof(t.so_tien)='integer' AND ABS(t.so_tien-c.gia_cuoc_vnd)>1000 AND (SELECT COUNT(*) FROM chuyen_di z WHERE z.chuyen_id=t.chuyen_id)=1;

-- DQ-R10 | Duy nhất | chuyen_di.chuyen_id
SELECT COUNT(*) FROM chuyen_di WHERE chuyen_id IS NOT NULL AND chuyen_id IN (SELECT chuyen_id FROM chuyen_di GROUP BY chuyen_id HAVING COUNT(*)>1);

-- DQ-R11 | Hợp lệ | chuyen_di.ket_thuc_luc
SELECT COUNT(*) FROM chuyen_di WHERE julianday(ket_thuc_luc)<julianday(dat_luc);

-- DQ-R12 | Kịp thời | chuyen_di.ghi_nhan_luc
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (julianday(ghi_nhan_luc)-julianday(ket_thuc_luc))*24>24;

-- DQ-R13 | Hợp lệ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di WHERE gia_cuoc_vnd IS NOT NULL AND (typeof(gia_cuoc_vnd)<>'integer' OR gia_cuoc_vnd<0);

-- DQ-R14 | Hợp lệ | chuyen_di.ket_thuc_luc
SELECT COUNT(*) FROM chuyen_di WHERE julianday(ket_thuc_luc)>julianday(:ngay_trich);

-- DQ-R15 | Đầy đủ | chuyen_di.ket_thuc_luc
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (ket_thuc_luc IS NULL OR TRIM(ket_thuc_luc)='');

-- DQ-R16 | Nhất quán | chuyen_di.ghi_nhan_luc
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND julianday(ghi_nhan_luc)<julianday(ket_thuc_luc);

-- DQ-R17 | Hợp lệ | thanh_toan.so_tien
SELECT COUNT(*) FROM thanh_toan WHERE trang_thai='thanh_cong' AND (so_tien IS NULL OR typeof(so_tien)<>'integer' OR so_tien<0);

-- DQ-R18 | Hợp lệ | chuyen_di.dat_luc
SELECT COUNT(*) FROM chuyen_di WHERE dat_luc IS NULL OR dat_luc NOT GLOB '????-??-?? ??:??' OR julianday(dat_luc) IS NULL OR strftime('%Y-%m-%d %H:%M',julianday(dat_luc))<>dat_luc;
