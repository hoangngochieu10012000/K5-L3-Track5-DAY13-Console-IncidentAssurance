# Phân công nhóm 4 người · Track 5 · Day 13

Repo: https://github.com/hoangngochieu10012000/K5-L3-Track5-DAY13-Console-IncidentAssurance

Lab này là gì: diễn tập sự cố trợ lý CaseCo làm lộ dữ liệu khách hàng, rồi bảo vệ capstone. Gồm Lab 13 (100 điểm), công nghệ bảo đảm (20 điểm), capstone (đạt / chưa đạt) và phiếu cá nhân.

## Thành viên

| Số | Tên GitHub | Vai diễn tập |
|---|---|---|
| Người 1 | hoangngochieu10012000 | Chỉ huy sự cố |
| Người 2 | buiquyanh9-ai | DPO |
| Người 3 | mynameduyjob | Kỹ thuật |
| Người 4 | ninhtrinhdev | Pháp chế + Truyền thông |

## Việc của từng người

| | Người 1 | Người 2 | Người 3 | Người 4 |
|---|---|---|---|---|
| Trước buổi | Fork, TEAM.md, gom capstone Ngày 12, lộ trình 12 tháng, bao-ve.md mục 1 | ngay-13/kpi.csv (3 chỉ số), capstone/van-hanh/kpi.csv (8–10 chỉ số) | Chạy check_setup.py và labkit --truoc-buoi, đẩy bài | Sổ tay sự cố v0, bao-ve.md mục 2–3 |
| Công nghệ (trước 23:59) | Bài E (ML-BOM) | Bài A (quét dữ liệu cá nhân) | Bài B và C (kho che, câu tấn công) | Bài D (niêm phong nhật ký) |
| Bảo vệ 7 phút | Sự cố (1′) | Hiện trạng, chi phí và chỉ số (2′) | Framework (2′) | Năm ưu tiên, quyết định cần ký (2′) |
| Sau bảo vệ | Mục Ngày 13 trong Charter | Sửa KPI | labkit --capstone, đẩy bài | Sửa sổ tay, bao-ve.md mục 4–5 |

Ai cũng tự làm slide cho phần mình nói. Ba chỉ số, ba chỗ không khớp và ba câu hỏi chung thì cả nhóm chốt cùng nhau. Mỗi người nộp phiếu đánh giá đồng đẳng và phiếu ra lớp riêng.

## Đổi vai trong các chu trình

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Phân loại sự cố | 2 | 4 | 3 |
| Chu trình 2 · Hợp đồng nhà cung cấp | 4 | 1 | 2 |
| Chu trình 3 · Ba chỉ số (trước buổi) | 3 | 2 | 1 |
| Lab 13 | 4 | 2 | 3 |

## Mốc nộp

| Hạn | Phải có | Lệnh kiểm |
|---|---|---|
| Trước 12:00 ngày học | Chu trình 3, gói vận hành, bao-ve.md mục 1–3, slide | `python3 -m labkit --truoc-buoi` |
| Cuối Lab 13 | Các file ngay-13/, ket-qua/ | `python3 -m labkit` |
| Trước 23:59 | Capstone bản cuối | `python3 -m labkit --capstone` |
| Trước 23:59 | Năm bài công nghệ | `python3 -m labkit --cong-nghe` |

Trên Windows dùng `py` thay `python3`, và chạy `$env:PYTHONUTF8 = "1"` trước.

## Lưu ý

- Không mở trước `du-lieu/tinh-huong/`. Bài C chỉ làm sau khi xong Bước 5.
- Không sửa `du-lieu/` và `scripts/`.
- Chủ của chỉ số hay hành động không được là IT, nhóm phát triển hay nhà cung cấp.
- Repo công khai: `TEAM.md` chỉ ghi tên GitHub, để trống họ tên và MSSV.
- `AGENTS.md` không cho AI viết hộ KPI, báo cáo, slide hay câu trả lời.
