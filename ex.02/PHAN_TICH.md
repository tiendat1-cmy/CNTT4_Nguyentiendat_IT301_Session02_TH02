# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem kho | Không cần nhập. | In từng sách, số thứ tự và tổng số đầu sách, số cuốn, giá trị kho. | Kho rỗng: Kho sách đang trống. |
| 2. Nhập sách | Mã sách và dữ liệu dạng chữ. Mã cũ: nhập số lượng. Mã mới: nhập tên, giá và số lượng. | Mã cũ: báo tồn cũ rồi báo tồn mới. Mã mới: thêm sách và báo số đầu sách. | Số lượng sai (0, số âm, số thập phân, chữ, bỏ trống): “Lỗi: Số lượng phải là số nguyên dương”. <br>Giá sai: “Lỗi: Giá bán phải là số nguyên dương”.<br> Mã trống: “Lỗi: Mã sách không được để trống”.<br> Mã trùng: “Lỗi: Mã sách <MÃ> đã có trong kho”. <br>Tên trống: “Lỗi: Tên sách không được để trống”. Kho giữ nguyên nếu có lỗi. |
| 3. Bán sách | Mã sách và số lượng muốn bán, nhập dưới dạng chữ. | Trừ số lượng và báo số sách còn lại. Bán hết thì tồn kho còn 0 cuốn. | Mã không có: “Lỗi: Mã sách <MÃ> không có trong kho”.<br> Số lượng sai: “Lỗi: Số lượng phải là số nguyên dương”.<br> Bán quá tồn: “Lỗi: Không đủ sách: còn &lt;n&gt; cuốn”. <br>Tồn kho giữ nguyên nếu có lỗi. |
| 4. Top 3 | Không cần nhập. | In tối đa 3 sách có số lượng tồn cao nhất. Nếu bằng nhau, giữ thứ tự sách trong kho. | Kho rỗng: Kho sách đang trống. |
| Menu | Lựa chọn từ 1 đến 5, nhập dưới dạng chữ. | Chạy chức năng đã chọn. Chọn 5 thì in “Đã đóng sổ kho. Hẹn gặp lại!” và thoát. | Lựa chọn sai: “Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.” <br>Sau đó hiện lại menu. |

## 2. Luồng chương trình

1. Tạo kho từ danh sách sách mẫu.
2. Hiện menu và đọc lựa chọn.
3. Nếu chọn nhập sách, kiểm tra mã. Mã cũ thì cộng số lượng; mã mới thì kiểm tra thông tin rồi thêm vào kho.
4. Nếu chọn bán sách, tìm sách và kiểm tra số lượng trước khi trừ tồn.
5. Nếu chọn xem kho hoặc Top 3, in thông tin mà không sửa kho.
6. Lặp lại các bước cho đến khi chọn thoát.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Không sắp xếp trực tiếp danh sách kho vì việc đó sẽ đổi thứ tự sách ban đầu. Chương trình tạo một danh sách phụ để xếp hạng rồi lấy 3 sách đầu tiên. Danh sách kho gốc không bị thay đổi. Với n là số đầu sách, danh sách phụ cần tối đa O(n) bộ nhớ.

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho | O(n) | Đi qua từng sách để in thông tin và tính tổng. |
| 2. Nhập sách | O(n) | Có thể phải tìm mã trong toàn bộ danh sách. |
| 3. Bán sách | O(n) | Có thể phải tìm sách trong toàn bộ danh sách. |
| 4. Top 3 | O(n log n) | Sắp xếp danh sách phụ gồm n sách. |

n là số đầu sách trong kho. Các hàm nghiệp vụ chỉ xử lý dữ liệu; chương trình menu phụ trách nhập và in.
