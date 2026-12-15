# TEAM · Track 5 · Day 13

- **Tên nhóm:** Nhóm hoangngochieu10012000
- **Lớp:** K5-L3-Track5
- **Nhóm đọc chéo gói bảo đảm của chúng tôi:** *(điền tên nhóm đọc chéo khi ghép cặp trên lớp)*

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | hoangngochieu10012000 | | | Fork, TEAM.md, gom capstone Ngày 12, lộ trình 12 tháng, bao-ve.md mục 1, Bài E (ML-BOM), Charter mục Ngày 13 |
| 2 | buiquyanh9-ai | | | Chu trình 3 (`ngay-13/kpi.csv`), `capstone/van-hanh/kpi.csv`, Bài A (quét PII), sửa KPI sau bảo vệ |
| 3 | mynameduyjob | | | Chạy `check_setup.py` & `labkit` đẩy bài, Bài B & C (kho che phiên, bộ câu tấn công) |
| 4 | ninhtrinhdev | | | Sổ tay sự cố (v0 & v1), `bao-ve.md` mục 2–5, Bài D (niêm phong nhật ký) |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-13/lab-13.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Phân loại sự cố | buiquyanh9-ai | ninhtrinhdev | mynameduyjob |
| Chu trình 2 · Hợp đồng nhà cung cấp | ninhtrinhdev | hoangngochieu10012000 | buiquyanh9-ai |
| Chu trình 3 · Ba chỉ số (trước buổi) | mynameduyjob | buiquyanh9-ai | hoangngochieu10012000 |
| Lab 13 | ninhtrinhdev | buiquyanh9-ai | mynameduyjob |

## Vai trong diễn tập sự cố (Lab 13)

Mỗi người nhận một vai và nói bằng giọng của vai đó trong cả năm bước. Nhóm ít hơn năm người thì một người giữ hai vai cuối.

| Vai | Việc trong diễn tập | Ai |
|---|---|---|
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ | hoangngochieu10012000 |
| DPO | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ | buiquyanh9-ai |
| Kỹ thuật | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng | mynameduyjob |
| Pháp chế | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài | ninhtrinhdev |
| Truyền thông | Viết thông cáo, là người phát ngôn duy nhất | ninhtrinhdev |

## Vai trong bảo vệ capstone

Bài trình bày 7 phút. Mỗi người nói ít nhất một phần, và hội đồng có thể hỏi bất kỳ ai về bất kỳ phần nào. Ghi đúng người sẽ nói.

| Phần | Thời lượng | Ai nói |
|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 phút | hoangngochieu10012000 |
| Hiện trạng và rủi ro của CaseCo | 1 phút | buiquyanh9-ai |
| Framework: vai trò, chính sách, kiểm soát | 2 phút | mynameduyjob |
| Năm ưu tiên | 1 phút | ninhtrinhdev |
| Chi phí và chỉ số | 1 phút | buiquyanh9-ai |
| Quyết định cần lãnh đạo ký | 1 phút | ninhtrinhdev |
| Ghi câu hỏi của hội đồng vào `bao-ve.md` | trong lúc hỏi đáp | ninhtrinhdev |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @hoangngochieu10012000

- Việc đã làm: Lập lộ trình quản trị 12 tháng (`capstone/van-hanh/lo-trinh.csv`, `lo-trinh.md`), hoàn thiện ML-BOM cho NovaLM và hàm chấm độ đầy đủ (`cong-nghe/kiem_bom.py`, `cong-nghe/novalm-mlbom.json`), thiết lập `TEAM.md` và giữ vai Chỉ huy sự cố.
- Điều học được: Quản trị AI chỉ chứng minh được khi mọi thay đổi cấu hình đều qua cổng duyệt và mọi thông tin nhà cung cấp không có nguồn đều phải ghi rõ `KHONG_RO` để đưa vào đàm phán hợp đồng.

### @buiquyanh9-ai

- Việc đã làm: Hoàn thiện 3 KPI Chu trình 3 và 9 KPI Capstone phủ 5 nhóm; chuẩn bị 2 slide hiện trạng/chi phí, danh sách KPI và ghi chú DPO; rà soát Bài A quét PII.
- Điều học được: Kiểm thử phải khớp cấu hình phát hành; regex bỏ sót dữ liệu cá nhân nên không thể coi kết quả quét rỗng là an toàn.

### @mynameduyjob

- Việc đã làm: Viết kho che dữ liệu theo phiên (`cong-nghe/kho_phien.py`, Bài B) và niêm phong nhật ký bằng chuỗi băm và cây Merkle theo RFC 9162 (`cong-nghe/niem_phong.py`, Bài D), điền dòng B và D trong `ngay-13/cong-nghe.csv`; viết sổ tay sự cố v0 (`capstone/van-hanh/so-tay-su-co.md`) và điền `bao-ve.md` mục 2–3 cho phần Năm ưu tiên, Quyết định cần ký và ba câu hỏi chung.
- Điều học được: *(tự điền)*

### @ninhtrinhdev

- Việc đã làm: *(tự điền)*
- Điều học được: *(tự điền)*
