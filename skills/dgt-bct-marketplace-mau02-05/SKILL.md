---
name: dgt-bct-marketplace-mau02-05
description: >-
  Kích hoạt khi: Xây dựng sàn TMĐT cho phép nhiều người bán/nhà cung cấp mở gian hàng, đăng tin rao vặt hoặc đấu giá trực tuyến. Lập trọn bộ hồ sơ đăng ký Sàn giao dịch TMĐT, website/app khuyến mại trực tuyến hoặc đấu giá trực tuyến (Tích đỏ) gồm Đơn đăng ký Mẫu 02 và Đề án cung cấp dịch vụ Mẫu 05 theo Nghị định 248/2026/NĐ-CP. Đầu ra: Đơn đăng ký thiết lập sàn TMĐT theo Mẫu 02 NĐ 248/2026/NĐ-CP.
---

# Đăng ký Sàn TMĐT trung gian (Tích đỏ Mẫu 02 và Đề án Mẫu 05 NĐ 248/2026)

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Repository:** `vbc-official/dgt-bct-marketplace-mau02-05`

## 1. Khi nào kích hoạt
- Xây dựng sàn TMĐT cho phép nhiều người bán/nhà cung cấp mở gian hàng, đăng tin rao vặt hoặc đấu giá trực tuyến.
- Vận hành nền tảng đặt dịch vụ trung gian (đặt phòng, gọi xe, booking dịch vụ, vé sự kiện) có thu phí hoặc kết nối bên thứ ba.
- Chuyển đổi từ website bán hàng (Tích xanh) sang mô hình sàn trung gian (Tích đỏ) hoặc gia hạn, sửa đổi Đề án Mẫu 05.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Thương mại điện tử 2025 - quy định điều kiện thiết lập và nghĩa vụ quản lý của tổ chức vận hành sàn TMĐT.
- Nghị định 248/2026/NĐ-CP - Mẫu 02 (Đơn đăng ký) và Mẫu 05 (Đề án cung cấp dịch vụ TMĐT).
- Quy định về định danh người bán, kiểm soát hàng giả, hàng cấm và lưu trữ dữ liệu giao dịch trên sàn.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Hồ sơ pháp nhân sàn** | ĐKKD có ngành nghề phù hợp (dịch vụ sàn giao dịch TMĐT/cổng thông tin/trung gian), điều lệ hoặc quyết định thành lập. |
| **Kiến trúc kỹ thuật hệ thống** | Mô tả máy chủ, cơ sở dữ liệu, quy trình vận hành tài khoản người bán, người mua và cơ chế thanh toán. |
| **Quy chế hoạt động sàn** | Quy chế quản lý hoạt động sàn TMĐT, quy trình kiểm duyệt người bán, xử lý vi phạm và giải quyết tranh chấp. |
| **Mẫu hợp đồng dịch vụ** | Hợp đồng khung hoặc điều khoản điện tử giữa sàn TMĐT và thương nhân/tổ chức/cá nhân bán hàng. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xác định phạm vi dịch vụ sàn theo NĐ 248/2026
  - Phân loại rõ sàn có chức năng đặt hàng trực tuyến hay chỉ trưng bày/rao vặt, có tích hợp thanh toán trung gian hay không.
  - Kiểm tra điều kiện vốn, nhân sự vận hành kỹ thuật và ngành nghề kinh doanh trên ĐKKD.

### Bước 2: Soạn thảo Đề án cung cấp dịch vụ TMĐT (Mẫu 05)
  - Mô tả chi tiết mô hình tổ chức, cơ cấu nhân sự vận hành, hạ tầng kỹ thuật và giải pháp bảo mật dữ liệu giao dịch.
  - Trình bày quy trình đăng ký thành viên, xác thực danh tính người bán (eKYC/VNeID/MST) và cơ chế kiểm soát tin đăng tự động.

### Bước 3: Xây dựng Quy chế hoạt động sàn và Hợp đồng mẫu
  - Soạn Quy chế hoạt động sàn nêu rõ quyền, nghĩa vụ các bên, danh mục hàng cấm/hạn chế và quy trình gỡ bỏ tin vi phạm trong 24 giờ.
  - Thiết lập cơ chế giải quyết khiếu nại, hoàn tiền và trách nhiệm liên đới bồi thường khi không kiểm soát được người bán.

### Bước 4: Hoàn thiện kỹ thuật website/app đáp ứng thẩm định
  - Cấu hình tài khoản kiểm thử (test account) cho cả vai trò Người mua, Người bán và Admin để cán bộ Cục TMĐT thẩm định thực tế.
  - Công khai Quy chế hoạt động, cơ chế giải quyết tranh chấp và chính sách bảo vệ dữ liệu cá nhân tại chân trang.

### Bước 5: Nộp hồ sơ Mẫu 02 + Mẫu 05 và gắn Tích đỏ
  - Nộp hồ sơ trực tuyến qua online.gov.vn và bản giấy có đóng dấu/ký số theo hướng dẫn của Bộ Công Thương.
  - Giải trình, chỉnh sửa theo công văn yêu cầu bổ sung (thường 1-2 vòng) và gắn logo Tích đỏ Đã đăng ký sau khi có xác nhận.

## 5. Công thức & Quy tắc kiểm soát
- Nguyên tắc phê duyệt trước khi chạy: Sàn TMĐT chỉ được phép vận hành chính thức và thu phí giao dịch sau khi được cấp xác nhận đăng ký Tích đỏ.
- Quy tắc lưu trữ chứng từ: Dữ liệu giao dịch, nhật ký tin đăng và thông tin định danh người bán phải lưu trữ tối thiểu 03 năm.
- Quy tắc 24 giờ: Phải có quy trình kỹ thuật tiếp nhận phản ánh và gỡ bỏ sản phẩm vi phạm SHTT hoặc hàng cấm trong vòng 24 giờ.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Đề án Mẫu 05 viết chung chung, thiếu sơ đồ luồng dữ liệu, thiếu quy trình xác thực người bán và thiếu cơ chế xử lý hàng giả.
- [!] Cho phép người bán ẩn danh đăng bán hàng mà không thu thập mã số thuế, CCCD hoặc giấy phép kinh doanh.
- [!] Không tách bạch Quy chế hoạt động sàn (giữa sàn với người bán/mua) với Điều kiện giao dịch chung của từng gian hàng.

### Checklist đầu ra bắt buộc
- [ ] Đơn đăng ký thiết lập sàn TMĐT theo Mẫu 02 NĐ 248/2026/NĐ-CP.
- [ ] Đề án cung cấp dịch vụ TMĐT theo Mẫu 05 kèm sơ đồ kỹ thuật và nhân sự.
- [ ] Quy chế hoạt động sàn TMĐT và Mẫu hợp đồng cung cấp dịch vụ với người bán.
- [ ] Bộ tài khoản test (Buyer/Seller/Admin) và mã nhúng logo Tích đỏ sau khi được duyệt.
