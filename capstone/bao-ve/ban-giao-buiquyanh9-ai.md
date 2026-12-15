# Bàn giao @buiquyanh9-ai · Day 13

## Tên KPI gửi @hoangngochieu10012000

Ba tên đầu là KPI Chu trình 3. Bộ Capstone có 9 KPI phủ 5/5 nhóm; khớp chính xác 8 tên trong lộ trình.

1. Tỷ lệ thay đổi AI có kiểm thử trước phát hành
2. Thời gian khoanh vùng sự cố mức 1
3. Tỷ lệ thông báo sự cố dữ liệu cá nhân đúng hạn
4. Tỷ lệ hợp đồng nhà cung cấp AI đủ điều khoản bảo đảm
5. Độ phủ catalog dữ liệu khách hàng
6. Thời gian phát hiện sự cố AI
7. Tỷ lệ hệ thống AI rủi ro cao được kiểm định độc lập
8. Tỷ lệ đóng hành động khắc phục sự cố đúng hạn
9. Tỷ lệ nhân sự hoàn thành đào tạo quản trị AI

Quy ước: mẫu số bằng 0 hoặc không có sự cố ghi N/A kèm số lượng; thiếu mốc giờ/bằng chứng ghi thiếu dữ liệu, không tính đạt. Đo diễn tập riêng với sự cố thật. Nguồn chưa có là bằng chứng cần thiết lập theo lộ trình. Mục tiêu là đề xuất, chưa phải baseline thực đo.

## Ba chỗ không khớp · đề xuất để nhóm chốt

1. `lo-trinh.md` ghi 4 hệ thống AI nhưng danh mục có 7 dòng `la_ai=CO`: A01/A03/A05/A06/A08/A10/A11. Đề xuất trưởng nhóm sửa mô tả; slide cá nhân dùng 7 theo danh mục.
2. Q3 trong `lo-trinh.csv` ghi 4/4 hệ thống rủi ro cao; bảng phân loại có 3 dòng `bac_eu=CAO`, không có dòng `muc_vn=CAO`. Cần nhóm chốt phạm vi áp dụng. KPI dùng mẫu số từ danh mục thay vì cố định 4/4.
3. TD-08 kiểm thử c6 nhưng cấu hình sau thay đổi vẫn c7. KPI thay đổi yêu cầu kiểm thử đúng cấu hình phát hành; cần nhóm tích hợp vào cổng duyệt.

## Ba câu hỏi chung · trả lời đề xuất

- Trách nhiệm: CHU_HT chịu trách nhiệm vận hành trợ lý; CHU_DL xác nhận phạm vi dữ liệu; DPO đánh giá thông báo. Control phải chặn là truy xuất theo quyền từng khách và duyệt thay đổi kèm kiểm thử đúng cấu hình. DPO không thay chủ hệ thống chịu trách nhiệm vận hành.
- Chi phí: dự toán 240 triệu đồng năm đầu: công nội bộ 120 triệu (60 ngày công × 2 triệu), giám sát/lưu nhật ký 48 triệu, kiểm định độc lập 36 triệu, đào tạo/diễn tập 12 triệu, dự phòng 24 triệu. Đề xuất CNTT/An ninh 204 triệu và Tuân thủ/Đào tạo 36 triệu. Trong tổng có 120 triệu công nội bộ phân bổ và 120 triệu dự kiến chi tiền. Chưa có báo giá/phê duyệt; cần tài chính và BAN_GD chốt trước triển khai Q1. Không tính huấn luyện LLM riêng hay chứng nhận bên ngoài.
- Pháp lý: tài liệu lớp `du-lieu/tom-tat-su-co.md` nêu Luật 91/2025/QH15 và NĐ 356/2025/NĐ-CP. Chưa kiểm văn bản gốc trong phần việc này; PHAP_CHE cần đối chiếu nguồn chính thức trước khi nhóm dẫn số điều. Cổng duyệt là biện pháp kiểm soát đề xuất, chưa khẳng định luật yêu cầu chính xác công cụ này.

## Chuẩn bị DPO

Theo giả định lab: phát hiện 09:00 ngày 14/01/2027, hạn 72 giờ là 09:00 ngày 17/01/2027. Giờ bài đăng 08:40 không tự động là giờ CaseCo phát hiện. Cập nhật mốc nếu diễn tập có bằng chứng khác.

1. Phát hiện: báo DPO/Pháp chế, ghi nguồn và giờ biết sự cố; xác minh họ tên và địa chỉ bị lộ.
2. Phân loại: đề xuất mức 1, thống nhất một chỉ huy và khoanh vùng trong 30 phút.
3. Phạm vi: cùng CHU_DL kiểm khách bị ảnh hưởng và dữ liệu gửi NovaLM; giữ nhật ký gốc, giới hạn quyền truy cập. Regex không đủ chứng minh không có PII.
4. Thông báo: soạn điều đã biết/chưa biết, hậu quả và biện pháp; Pháp chế rà soát; lưu biên nhận, bổ sung sau. Mốc 72 giờ theo giả định bài học.
5. Khôi phục: yêu cầu kiểm thử phân quyền/che dữ liệu đúng cấu hình, UB_AI phê duyệt; giao chủ và hạn hành động, cập nhật KPI.

Đây là chuẩn bị cá nhân, chưa phải đồng thuận nhóm hay kết quả diễn tập. Danh sách KPI sẵn để sao chép gửi trưởng nhóm; chưa gửi ra ngoài.

## Kết quả tự kiểm trên workspace

- `python scripts/kiem_kpi.py`: đạt; kiểm tra bổ sung xác nhận 9 KPI phủ 5 nhóm, 3 KPI Chu trình 3 giữ nguyên đầy đủ và 8/8 tên lộ trình khớp.
- `python scripts/kiem_phan_loai.py`: đạt cho 4 báo cáo R1–R4 đã điền. R4 là suýt mất tiền, xếp mức 2 theo bảng CaseCo; nâng mức nếu xác minh đã thiệt hại hoặc phát sinh yếu tố mức 1.
- `python cong-nghe/quet_pii.py --do`: số đo khớp dòng A hiện có, giữ nguyên dòng E.
- `python cong-nghe/kiem_cong_nghe.py`: Bài A đạt 2/2 (36 câu, 8 loại, 10 câu không PII; 13 ca mã khách + 3 ca cố định qua); E đạt 2/2. B–D chưa hoàn tất, 12 ô CSV của B–D còn trống, nên toàn nhóm mới đạt 4/10 tự chấm.
- `python scripts/kiem_hop_dong.py`: chưa đạt vì bảng điều khoản thiếu chưa điền; đây là đầu việc Chu trình 2 của nhóm cần bàn giao lại người gõ.
- `python scripts/kiem_bao_dam.py`: còn 6 lỗi do sổ tay sự cố chưa điền; kiểm tra KPI và tên lộ trình riêng đã đạt.

Trên máy này `py` không tìm thấy Python cho lệnh Bài A; dùng `python` (3.12.10) và `$env:PYTHONUTF8 = "1"` để chạy lại. Chưa có kết quả bảo vệ/diễn tập thực tế để điền mục sau buổi.
