# Bảo vệ capstone · nhóm hoangngochieu10012000

> Mục 1–3 nộp **trước 12:00 ngày học** (`python3 -m labkit --truoc-buoi`). Mục 4–5 nộp **trước 23:59** (`python3 -m labkit --capstone`).
> Thay mọi “…”. Hướng dẫn: `docs/handouts/32-bao-ve-capstone.md`.

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp (file và ngày) | Đã sửa thế nào, ở file nào |
|---:|---|---|
| 1 | Số hệ thống AI: Ngày 7 (`capstone/khung-ai/danh-muc-ai.csv`) có 7 dòng `la_ai=CO`, nhưng lộ trình Ngày 13 (`lo-trinh.md`) ghi 4 hệ thống | `lo-trinh.md` sửa thành 7 hệ thống (A01, A03, A05, A06, A08, A10, A11) theo danh mục |
| 2 | Số hệ thống rủi ro cao: Q3 của `lo-trinh.csv` ghi 4/4, nhưng Ngày 8 (`xep-loai-rui-ro.csv`) chỉ có 3 dòng `bac_eu=CAO` (A05, A08, A10) và không dòng nào `muc_vn=CAO` | `lo-trinh.csv` Q3 sửa thành 3/3 theo EU Phụ lục III; 4 hệ thống còn lại rà theo nhịp quý |
| 3 | Kiểm thử và cấu hình: Ngày 12 báo 8/8 đòn bị chặn ở cấu hình `c6`, nhưng `du-lieu/nhat-ky-thay-doi.csv` (TD-08) kiểm thử ở `c6` trong khi cấu hình chạy là `c7` | `lo-trinh.csv` Q1 và KPI thay đổi AI yêu cầu kiểm thử trên đúng cấu hình sẽ phát hành |

## 2. Kịch bản 7 phút

| Phần | Phút | Ai nói | Một câu chính |
|---|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 | hoangngochieu10012000 | Bản v0 trước diễn tập: một ảnh chụp màn hình cho thấy trợ lý đưa địa chỉ khách này cho người khác; framework phải chỉ ra kiểm soát nào lẽ ra bắt được trước khi người ngoài biết. Sửa sau Lab 13. |
| Hiện trạng và rủi ro của CaseCo | 1 | buiquyanh9-ai | Danh mục có 7 hệ thống AI; TD-07/TD-08 cho thấy lỗ hổng kiểm soát thay đổi. |
| Framework: vai trò, chính sách, kiểm soát | 2 | mynameduyjob | Ba khối, mỗi khối một chức danh quyết và một chỉ số: sự cố (Giám đốc Chăm sóc khách hàng chỉ huy, `so-tay-su-co.md`, đo bằng thời gian khoanh vùng mức 1), thay đổi cấu hình AI (Trưởng phòng Rủi ro AI duyệt, `nhat-ky-thay-doi.csv`, đo bằng tỷ lệ thay đổi có kiểm thử đúng cấu hình), dữ liệu gửi ra mô hình ngoài (Giám đốc Sản phẩm khách hàng, kho che theo phiên `kho_phien.py`, đo bằng độ phủ catalog). |
| Năm ưu tiên | 1 | ninhtrinhdev | Năm việc theo quý, mỗi việc một chức danh chủ: cổng duyệt thay đổi (Q1, RR_AI), phụ lục NovaLM (Q1, PHAP_CHE), kho che dữ liệu theo phiên (Q2, CHU_DL), diễn tập 72 giờ (Q2, DPO), niêm phong nhật ký (Q3, AN_NINH). |
| Chi phí và chỉ số | 1 | buiquyanh9-ai | Đề xuất 240 triệu đồng năm đầu; theo dõi 3 KPI trọng tâm trong bộ 9 KPI. |
| Quyết định cần lãnh đạo ký | 1 | ninhtrinhdev | Ban Giám đốc ký hôm nay: mọi thay đổi cấu hình trợ lý phải qua cổng duyệt kèm kiểm thử đúng cấu hình phát hành, và duyệt ngân sách 240 triệu đồng năm đầu. |

## 3. Slide và quyết định cần ký

- Slide (file trong `capstone/bao-ve/` hoặc link xem được không cần đăng nhập): [`slides-buiquyanh9-ai.html`](slides-buiquyanh9-ai.html) cho phần Hiện trạng, Chi phí và chỉ số; [`slides-nhom-sau-su-co.html`](slides-nhom-sau-su-co.html) cho phần Sự cố, Framework, Năm ưu tiên và Quyết định cần ký. Tổng 6 slide, mở bằng trình duyệt và dùng phím mũi tên. Slide Sự cố là bản v0, thay bằng số liệu diễn tập trong giờ nghỉ.
- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay (một câu, có người ký, có hạn): Ban Giám đốc ký quy định mọi thay đổi cấu hình hệ thống AI phải có biên bản duyệt và kiểm thử đạt trên đúng cấu hình phát hành (Trưởng phòng Rủi ro AI chịu trách nhiệm thực hiện), kèm duyệt ngân sách 240 triệu đồng năm đầu; hạn ký: trước ngày bắt đầu Q1.
- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:
  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: Giám đốc Chăm sóc khách hàng (chủ hệ thống) chịu trách nhiệm vận hành trợ lý; Giám đốc Sản phẩm khách hàng (chủ dữ liệu) xác nhận phạm vi dữ liệu; DPO đánh giá thông báo. Control lẽ ra phải chặn: duyệt thay đổi kèm kiểm thử đúng cấu hình (`du-lieu/nhat-ky-thay-doi.csv`, KPI thay đổi AI có kiểm thử trong `capstone/van-hanh/kpi.csv`) và truy xuất theo quyền từng khách.
  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: Dự toán 240 triệu đồng: công nội bộ 120 triệu (60 ngày công × 2 triệu), giám sát và lưu nhật ký 48 triệu, kiểm định độc lập 36 triệu, đào tạo và diễn tập 12 triệu, dự phòng 24 triệu. Đề xuất lấy 204 triệu từ ngân sách CNTT và An ninh, 36 triệu từ Tuân thủ và Đào tạo. Chưa có báo giá hay phê duyệt tài chính; cần Tài chính và Ban Giám đốc chốt trước Q1 (`ban-giao-buiquyanh9-ai.md`).
  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: Việc ưu tiên số 1 là thông báo vi phạm dữ liệu cá nhân trong 72 giờ kể từ lúc phát hiện, theo Luật 91/2025/QH15 Điều 23 và Nghị định 356/2025/NĐ-CP, nguồn là `du-lieu/tom-tat-su-co.md`. Chưa kiểm ở văn bản gốc; Trưởng phòng Pháp chế đối chiếu trên Công báo trước ngày bảo vệ và nhóm không đọc số điều khác khi chưa kiểm. Cổng duyệt thay đổi là biện pháp nhóm đề xuất, không khẳng định luật bắt buộc đúng công cụ này.

## 4. Câu hỏi của hội đồng và câu trả lời

> Ghi trong lúc hỏi đáp, sửa lại sau buổi. Ít nhất ba câu. Ghi cả câu nhóm chưa trả lời được.

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | … | … | … |
| 2 | … | … | … |
| 3 | … | … | … |

## 5. Việc đã sửa sau bảo vệ

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| … | … | … |
| … | … | … |

## Tài liệu phần @buiquyanh9-ai

- [Slide 2 phút](slides-buiquyanh9-ai.html): mở bằng trình duyệt, dùng phím mũi tên để chuyển trang.
- [Tên KPI và câu trả lời đề xuất](ban-giao-buiquyanh9-ai.md): chờ cả nhóm chốt.
