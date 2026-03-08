# 🚀 HỆ THỐNG THỰC NGHIỆM VI MÔ (TINY EXPERIMENTS) v2.0

Chào mừng bạn đến với hệ thống ra quyết định đầu tư tối giản và tự động. Đây không chỉ là nơi ghi chép, mà là một **"Cỗ máy diệt trừ cảm tính"** trong giao dịch.

## 📂 1. Cấu trúc Thư mục
- **`.experiments/`**: Nơi lưu trữ các "Phiếu Thực Nghiệm" (EXP). Mỗi lệnh mua/bán phải là một thực nghiệm có kế hoạch và rủi ro rõ ràng.
- **`.notes/`**: Nơi lưu trữ các ghi chú nghiên cứu, quan sát vĩ mô, hoặc phân tích mã cổ phiếu.
- **`.agent/skills/`**: "Bộ não" của các đặc vụ AI hỗ trợ bạn.
- **`scripts/`**: Các công cụ tự động hóa (ví dụ: `fetch_metrics.py` để lấy giá cổ phiếu thật).
- **`INDEX.md`**: Bản đồ tri thức duy nhất. Mọi thứ được tự động phân loại tại đây.

## 🤖 2. Đội ngũ Đặc vụ (Agents)
Hệ thống vận hành bởi 4 thực thể chuyên biệt:
1.  **Chỉ huy (`director`)**: Điều phối toàn bộ quy trình. Đảm bảo bạn đi đúng luồng "Ghi chú -> Phản biện -> Lưu trữ".
2.  **Huấn luyện viên (`trading-coach`)**: Chuyên gia rủi ro. Sẵn sàng "chửi bới" nếu bạn đu đỉnh hoặc không có điểm cắt lỗ. Luôn soi xét các biến cố "Thiên nga đen".
3.  **Thủ thư (`librarian`)**: Tự động dọn dẹp và phân loại ghi chú vào `INDEX.md` dựa trên thẻ `#tag`.
4.  **Người giải thích (`explainer`)**: Biến những thuật ngữ tài chính hại não thành ví dụ dễ hiểu cho trẻ em 10 tuổi.

## 🔄 3. Quy trình Vận hành (SOP)
1.  **Ghi chép**: Bạn nảy ra ý tưởng mới? Viết ngay vào `.notes/`.
2.  **Thực nghiệm**: Nếu muốn mua/bán? Tạo 1 file EXP trong `.experiments/` (dùng `EXP-template.md`).
3.  **Đối mặt**: Đọc phản biện của `trading-coach` trong file EXP đó. Điền mức giá **Cắt lỗ dứt khoát**.
4.  **Kiểm chứng**: Sử dụng `scripts/fetch_metrics.py` để xem số liệu thực tế (Giá Henry Hub, Tương quan cổ phiếu).
5.  **Kết luận**: Ghi lại kết quả sau khi đóng lệnh để rút bài học kỷ luật.

## 🛠️ 4. Công cụ hỗ trợ
- Chạy lệnh sau để kiểm tra biến động mã cổ phiếu (ví dụ GAS):
  `python scripts/fetch_metrics.py GAS --period 1mo`
- So sánh giá GAS với giá Khí thế giới (NG=F):
  `python scripts/fetch_metrics.py GAS --compare NG=F --period 1y`

---
**Triết lý:** *Dữ liệu thắng cảm xúc. Kỷ luật thắng may mắn.*
