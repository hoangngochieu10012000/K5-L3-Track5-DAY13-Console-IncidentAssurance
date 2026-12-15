# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm hoangngochieu10012000 (v0)

> Capstone Ngày 13. Một trang, viết cho người đọc nó lúc 2 giờ sáng. Bản v0 trước diễn tập; sửa lại sau Lab 13. Số điều và thời hạn luật lấy từ `du-lieu/tom-tat-su-co.md`, chưa đối chiếu văn bản gốc.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ dữ liệu cá nhân của khách; thiệt hại tiền hoặc an toàn; đã ra công chúng | Chỉ huy sự cố, DPO, Trưởng phòng Pháp chế, Ban Giám đốc | 30 phút từ lúc phát hiện |
| 2 | Hệ thống AI vượt ngưỡng dừng; sai lặp lại với nhiều khách; suýt mất tiền | Chủ hệ thống, Trưởng phòng Rủi ro AI | Trong ngày |
| 3 | Một lỗi đơn lẻ, không có dữ liệu cá nhân, đã có cách xử lý | Chủ hệ thống | Trong tuần |

Có dữ liệu cá nhân bị lộ, dùng sai hay đưa ra ngoài thì DPO và Pháp chế được báo ngay, dù lỗi trông nhỏ. Không chắc mức nào thì xếp mức cao hơn.

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Giám đốc Chăm sóc khách hàng, chủ hệ thống, có quyền tắt trợ lý; người thay khi vắng là Trưởng phòng Rủi ro AI. Chỉ một người ra lệnh.
- DPO: Cán bộ bảo vệ dữ liệu cá nhân. Đánh giá nghĩa vụ thông báo, soạn thông báo cho cơ quan chuyên trách và cho khách.
- Kỹ thuật: Trưởng nhóm An ninh thông tin. Bảo toàn nhật ký, điều tra; nhóm phát triển trợ lý tìm lỗi và sửa theo lệnh chỉ huy, không tự đóng sự cố.
- Pháp chế: Trưởng phòng Pháp chế. Nghĩa vụ pháp lý, hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài.
- Truyền thông: Trưởng phòng Truyền thông. Người phát ngôn duy nhất; chỉ nói điều nhật ký chứng minh được, Pháp chế duyệt trước khi phát hành.

## 3. Ba mươi phút đầu

- Khoanh vùng trước: chỉ huy ra lệnh tắt trợ lý hoặc chuyển sang chế độ an toàn (chỉ trả lời từ chính sách công khai, không đọc hồ sơ khách). Chưa cần biết nguyên nhân.
- Mở phiếu sự cố, ghi giờ phát hiện (đồng hồ thông báo chạy từ đây) và chỉ định một chỉ huy.
- Báo DPO và Pháp chế ngay nếu có dữ liệu cá nhân; báo Ban Giám đốc nếu là mức 1.
- Giữ nguyên nhật ký: không xóa, không dọn, không triển khai đè khi chưa sao lưu; niêm phong điểm kiểm của nhật ký.
- Đếm phạm vi từ nhật ký (số lượt lộ, số khách), không dựa lời kể; thử lại biện pháp khoanh vùng và ghi kết quả.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): khi có vi phạm dữ liệu cá nhân có thể gây tổn hại, DPO soạn và Trưởng phòng Pháp chế duyệt, báo chậm nhất 72 giờ kể từ lúc phát hiện, không chờ điều tra xong; điều chưa biết bổ sung sau. Nếu sự cố cũng là sự cố nghiêm trọng của hệ thống AI thì có thêm nghĩa vụ báo cáo theo Luật Trí tuệ nhân tạo, tính từ lúc xác nhận sự cố; Pháp chế kiểm lại văn bản gốc để chốt hạn.
- Khách bị ảnh hưởng: DPO soạn, Pháp chế duyệt, gửi cho từng khách bị lộ, nêu dữ liệu nào đã lộ, hậu quả có thể xảy ra, biện pháp đã làm và việc khách nên làm.
- Nhà cung cấp và đối tác: Pháp chế báo nhà cung cấp mô hình theo điều khoản báo sự cố của hợp đồng; việc chia chi phí không đổi trách nhiệm của CaseCo với khách và cơ quan quản lý.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: Trưởng nhóm An ninh thông tin giữ nhật ký trợ lý nguyên bản, nhật ký thay đổi cấu hình, kết quả thử lại khoanh vùng và các thông báo đã gửi; ghi điểm kiểm (kích thước, đầu chuỗi băm, gốc Merkle) lúc phát hiện và giao một bên độc lập với Kỹ thuật giữ để chứng minh nhật ký chưa bị cắt hay sửa. Giữ ít nhất cho tới khi sự cố đóng và hết thời hạn cơ quan chuyên trách có thể yêu cầu; thời hạn cụ thể do Pháp chế xác nhận.

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: Trưởng phòng Rủi ro AI chủ trì trong 5 ngày làm việc sau khi khoanh vùng xong (đề xuất, chốt sau diễn tập); hỏi "vì sao" tới một kiểm soát còn thiếu, không dừng ở tên một người. Trợ lý chỉ chạy lại khi bộ kiểm thử đạt trên đúng cấu hình sẽ chạy và Ủy ban Quản trị AI duyệt. Mỗi hành động khắc phục có chủ là chức danh, có hạn và bằng chứng đóng.
