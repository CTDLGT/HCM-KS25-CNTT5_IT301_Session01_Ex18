# Phân tích và thiết kế: báo cáo tồn kho cuối ngày

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_valid` | Một sản phẩm (`dict`) | `True` nếu giá là số nguyên dương | Giá bằng 0, âm, số thực hoặc boolean trả về `False`. |
| `inventory_summary` | Danh sách sản phẩm (`list[dict]`) | Dict gồm `valid`, `out_of_stock`, `stock_value`, `cheapest`, `priciest` và `skipped` | Bỏ dòng giá lỗi. Tồn kho từ 0 trở xuống tính là hết hàng và góp 0 đồng. Giá bằng nhau giữ mã đầu tiên. Nếu không có sản phẩm hợp lệ, hai mã là `None`. |
| `restock_list` | Danh sách sản phẩm và số lượng `k` (`int`) | Danh sách tối đa `k` mã hợp lệ theo tồn kho tăng dần | Tồn kho bằng nhau giữ thứ tự gốc. Nếu `k <= 0` hoặc không có sản phẩm hợp lệ, trả về `[]`. Nếu `k` vượt số sản phẩm hợp lệ, trả về tất cả các mã hợp lệ. |
| `summary_message` | Danh sách sản phẩm (`list[dict]`) | Chuỗi tóm tắt, tiền được định dạng bằng `format_money` | Nếu không có sản phẩm hợp lệ, trả về thông báo riêng kèm số dòng bị bỏ qua. |

## 2. Các biến của inventory_summary và bảng chạy tay

Giữ bốn biến đếm và cộng dồn gồm `valid`, `out_of_stock`, `stock_value` và `skipped`. Hai cặp `lowest_price` và `cheapest`, `highest_price` và `priciest` lưu giá và mã cực trị. Mỗi cặp bắt đầu bằng `None` và cập nhật khi gặp giá thấp hơn hoặc cao hơn hẳn. Sau mỗi dòng, các biến mô tả đúng phần danh sách đã duyệt.

| Sản phẩm | Giá (đồng) | Tồn kho | Hợp lệ | Hết hàng | Giá trị tồn (đồng) | Rẻ nhất | Đắt nhất | Bỏ qua |
|---|---:|---:|---:|---:|---:|---|---|---:|
| SP01 | 259.000 | 12 | 1 | 0 | 3.108.000 | SP01 | SP01 | 0 |
| SP02 | 1.490.000 | 3 | 2 | 0 | 7.578.000 | SP01 | SP02 | 0 |
| SP03 | 99.000 | 0 | 3 | 1 | 7.578.000 | SP03 | SP02 | 0 |
| SP04 | 99.000 | -2 | 4 | 2 | 7.578.000 | SP03 | SP02 | 0 |
| SP05 | 0 | 40 | 4 | 2 | 7.578.000 | SP03 | SP02 | 1 |
| SP06 | 459.000 | 5 | 5 | 2 | 9.873.000 | SP03 | SP02 | 1 |

SP04 bằng giá SP03 nên mã rẻ nhất vẫn là SP03. SP05 bị bỏ qua do giá bằng 0. SP03 và SP04 đều tính là hết hàng, vì vậy tổng không đổi ở hai lượt này.

## 3. Danh sách nhập thêm

`inventory_summary` chỉ cần một số lượng biến cố định nên có thể cộng dồn khi duyệt. `restock_list` phải trả các mã theo thứ tự tồn kho, nên lọc vào một list riêng rồi sắp xếp list đó. Python sắp xếp ổn định, vì vậy hai sản phẩm cùng tồn kho giữ đúng thứ tự xuất hiện.

```text
Nếu k không dương, trả danh sách rỗng
Tạo danh sách riêng gồm các sản phẩm hợp lệ theo thứ tự ban đầu
Sắp xếp ổn định danh sách riêng theo tồn kho tăng dần
Lấy mã từ tối đa k sản phẩm đầu tiên và trả về
```

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `is_valid` | O(1) | O(1) |
| `inventory_summary` | O(n) | O(1) |
| `restock_list` | O(n + m log m) trong trường hợp xấu nhất, với `m` là số sản phẩm hợp lệ | O(m), kể cả danh sách trả về |
| `summary_message` | O(n) do gọi `inventory_summary` | O(1) ngoài chuỗi trả về |

`n` là số sản phẩm đầu vào. Bảng dùng mô hình dữ liệu của bài với độ dài mã và kích thước số được xem là cố định. Khi `k <= 0`, `restock_list` trả về ngay trong O(1) thời gian và bộ nhớ.

## 5. Kết quả chạy

`python ton_kho.py` in đúng kịch bản mẫu. Tóm tắt có 5 sản phẩm hợp lệ, 2 hết hàng, 1 dòng lỗi và tổng giá trị 9.873.000đ. Với `k = 3`, kết quả là `['SP04', 'SP03', 'SP02']`. Với `k = 10`, kết quả là `['SP04', 'SP03', 'SP02', 'SP06', 'SP01']`. Thứ tự gốc vẫn là SP01 đến SP06.

`python kiem_tra.py` đạt **5/5** mục.

| Mục kiểm tra | Kết quả |
|---|---|
| Sản phẩm hợp lệ | Đạt |
| Tóm tắt tồn kho của ví dụ | Đạt |
| Tóm tắt duyệt một lượt, bộ nhớ phụ O(1) | Đạt |
| Danh sách cần nhập thêm | Đạt |
| Thông báo cuối ngày | Đạt |

## Nghiên cứu mở rộng

`tracemalloc` ghi nhận các vùng nhớ do Python cấp phát trong lúc theo dõi. Số đỉnh là mức lớn nhất trong khoảng chạy hàm. Script tạo dữ liệu đầu vào trước khi bật bộ đo để tập trung vào phần cấp phát khi tính toán.

`sys.getsizeof(products)` trả về kích thước trực tiếp của đối tượng list. Giá trị **1.624.056 byte** chưa tính các dict sản phẩm và các đối tượng mà chúng tham chiếu.

| Cách viết | Bộ nhớ đỉnh với 200.000 sản phẩm |
|---|---|
| `inventory_summary` trực tiếp | 340 byte |
| Tóm tắt sau khi lọc sản phẩm hợp lệ vào list | 1.443.916 byte |
| Tính giá trị tồn kho qua list trung gian | 6.403.576 byte |
| Tính giá trị tồn kho qua biểu thức sinh | 448 byte |

Máy đo dùng Python 3.12.9 trên Windows 11 với bộ xử lý Intel64 Family 6 Model 186 Stepping 3.

Script dùng 200.000 sản phẩm, gồm 20.000 dòng giá 0. Hai cách tóm tắt cho cùng dict kết quả. Phiên bản trực tiếp giữ một số biến cố định nên cần O(1) bộ nhớ phụ. Phiên bản lọc trước giữ tham chiếu đến từng sản phẩm hợp lệ nên cần O(n) bộ nhớ phụ trong trường hợp xấu nhất.

Hai phép đo còn lại chỉ tính giá trị tồn kho. List trung gian giữ các giá trị cho tới khi cộng xong nên cần O(n) bộ nhớ phụ. Biểu thức sinh chuyển từng giá trị cho `sum` nên cần O(1) bộ nhớ phụ theo mô hình dữ liệu của bài. Hai cách đều cho tổng **144.280.610.000 đồng**, bằng trường `stock_value` trong kết quả tóm tắt. Chạy `python nghien_cuu.py` để kiểm chứng trên máy khác.

Nguồn đã đọc:

1. [Python tracemalloc](https://docs.python.org/3.12/library/tracemalloc.html#tracemalloc.get_traced_memory)
2. [Python sys.getsizeof](https://docs.python.org/3.12/library/sys.html#sys.getsizeof)

*Bản tham khảo có hỗ trợ AI. Đề yêu cầu tự làm phần mã và phân tích chính theo mức AI-0.*
