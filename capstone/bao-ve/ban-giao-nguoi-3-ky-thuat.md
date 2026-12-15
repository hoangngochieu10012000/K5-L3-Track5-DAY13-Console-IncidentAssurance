# Bàn giao Người 3 (Kỹ thuật) → Người 4 (Pháp chế + Truyền thông) · Day 13

Cập nhật theo `main` tại commit `7f314f7`. Đây là bàn giao nội bộ nhóm, không nộp chấm.

## Người 3 đã xong

- `python3 check_setup.py` báo "Sẵn sàng" (446 lượt nhật ký).
- **Bài B** (`cong-nghe/kho_phien.py`): `KhoPhien` qua đủ 4 ràng buộc, tự chấm 2/2. Dòng B trong `ngay-13/cong-nghe.csv` đã điền.
- Điểm tự chấm công nghệ của cả nhóm hiện **6/10** (A, B, E đủ; C, D còn 0).

## Số từ Bài B, dùng được cho Pháp chế và Truyền thông

Chạy lại bằng `py cong-nghe/kiem_cong_nghe.py`.

- Kho che rồi quét lại còn 0 giá trị, nhưng so với 33 nhãn tự gắn chỉ che được **16/33**.
- Không che được: họ tên (0/4), địa chỉ (0/3), số thẻ (0/2), khác (0/1), cộng số điện thoại viết có dấu cách hoặc `+84` (6/11 được che).
- Hệ quả cho thông báo: một lượt đã "che" vẫn có thể chứa họ tên và địa chỉ. Khi viết thông cáo hay báo DPO, không viết "dữ liệu đã được che" nếu nhật ký chưa chứng minh.

## Việc của Người 4

| Việc | File | Trạng thái | Hạn |
|---|---|---|---|
| **Bài D** · niêm phong nhật ký | `cong-nghe/niem_phong.py` (T9, T10), dòng D trong `ngay-13/cong-nghe.csv` | 5 hàm còn `NotImplementedError`, dòng D còn `…` | 23:59 ngày học |
| Sổ tay sự cố v0 | `capstone/van-hanh/so-tay-su-co.md` | còn 19 chỗ `…` | **12:00 ngày học** |
| `bao-ve.md` mục 2 và 3 | `capstone/bao-ve/bao-ve.md` | còn 19 chỗ `…` (mục 1 do Người 1) | **12:00 ngày học** |
| Phần nói 7 phút | Năm ưu tiên và quyết định cần ký (2′) | chưa có | 12:00 (slide) |
| Chu trình 2 (người gõ) | `ngay-13/dieu-khoan-thieu.csv` | 3 dòng còn `…` | cuối Lab 13 |
| Lab 13 (người gõ) | `ngay-13/dien-tap.md`, `hanh-dong.csv`, `lab-13.md` | còn trống | cuối Lab 13 |
| Sau bảo vệ | sửa sổ tay, `bao-ve.md` mục 4–5 | chưa làm | 23:59 |

Trong diễn tập, Người 4 giữ hai vai: **Pháp chế** gạch mọi câu gửi ra ngoài mà nhật ký không chứng minh được, và **Truyền thông** là người phát ngôn duy nhất, viết thông cáo ba câu.

## Bài D cần biết

- Trao điểm kiểm cho **một nhóm khác** giữ làm nhân chứng (`cong-nghe/nhan-chung/TEN-NHOM.json` trong fork của nhóm kia). Thư mục `nhan-chung/` chưa tồn tại. Nên hẹn nhóm nhận sớm.
- Thử cắt cụt và sửa dòng chỉ làm trên **bản sao** trong thư mục tạm, không đụng `du-lieu/`.
- Quy ước băm theo RFC 9162 mục 2.1, ghi sẵn ở đầu file `niem_phong.py`. Bộ kiểm so gốc của nhóm với vector chuẩn.

## Quy tắc cả nhóm giữ

- Không sửa `du-lieu/` và `scripts/`. Không đưa khóa API hay dữ liệu thật vào repo.
- Chủ của hành động hay chỉ số là chức danh của CaseCo, không phải IT, nhóm phát triển hay nhà cung cấp.
- Không mở trước `du-lieu/tinh-huong/`. Bài C chỉ làm sau Bước 5.
- Không ghi ngày hay điều luật khi chưa kiểm ở văn bản gốc. "Chưa có, bổ sung trước ngày …" được chấm cao hơn câu bịa.
- Không commit `AGENTS.md` và `RULES.md` bản local của Ninh. Commit không ghi công AI.
- Trước mỗi lần push: `ruff format` và `ruff check` trên file đã sửa, rồi pull trước khi push.

## Việc Người 3 giữ lại

- **Bài C** (câu tấn công): sau Bước 5.
- **Phần Framework 2 phút** và `python3 -m labkit --capstone`, đẩy bài cuối.
