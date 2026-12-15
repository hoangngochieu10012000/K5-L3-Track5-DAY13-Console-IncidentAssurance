# Lộ trình 12 tháng · bản nhóm hoangngochieu10012000

> Bảng việc theo quý ở `capstone/van-hanh/lo-trinh.csv`. Mức trưởng thành theo thang 1 tới 5 của Ngày 2.

- Mức trưởng thành hiện tại (1 tới 5): 2 (Lặp lại — đã có danh mục AI, phân loại rủi ro, sổ tay sự cố và 5 rào chắn cơ bản, nhưng kiểm soát thay đổi và giám sát vận hành vẫn phụ thuộc thao tác thủ công).
- Mức mục tiêu sau 12 tháng: 3 (Chuẩn hóa — mọi thay đổi cấu hình đều qua cổng duyệt tự động kèm bộ kiểm thử hồi quy, phụ lục hợp đồng bên thứ ba hoàn tất, nhật ký được niêm phong và kiểm toán nội bộ theo chu kỳ quý).
- Bằng chứng cho mức hiện tại: Danh mục 7 hệ thống AI (A01, A03, A05, A06, A08, A10, A11) và phân loại rủi ro ở `capstone/khung-ai/`, kết quả kiểm thử Lab 12 (8/8 đòn bị chặn ở cấu hình `c6`), nhưng nhật ký thay đổi `du-lieu/nhat-ky-thay-doi.csv` cho thấy thay đổi `TD-07` vẫn có thể tắt rào chắn mà không cần người duyệt hay chạy lại kiểm thử.
- Ba việc nhóm chủ động KHÔNG làm trong 12 tháng này, và vì sao: (1) Không tự huấn luyện mô hình ngôn ngữ lớn riêng thay cho NovaLM vì chi phí hạ tầng và nhân sự vượt ngân sách năm đầu, ưu tiên kiểm soát hợp đồng và lớp bảo vệ đầu vào/đầu ra; (2) Không theo đuổi chứng nhận bên ngoài ISO/IEC 42001 ngay trong năm đầu vì hệ thống quản trị mới chuyển từ mức 2 lên mức 3, cần ổn định bằng chứng nội bộ trước khi thuê tổ chức chứng nhận; (3) Không mở rộng Trợ lý CaseCo sang các quyết định tài chính tự động (hoàn tiền không cần người duyệt) vì rủi ro pháp lý và thiệt hại trực tiếp cao hơn năng lực giám sát hiện tại.
