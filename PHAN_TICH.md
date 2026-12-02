# Phân tích và thiết kế: báo cáo tồn kho cuối ngày

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_valid` | Một sản phẩm (`dict`) | | |
| `inventory_summary` | Danh sách sản phẩm (`list[dict]`) | | |
| `restock_list` | Danh sách sản phẩm và số lượng `k` (`int`) | | |
| `summary_message` | Danh sách sản phẩm (`list[dict]`) | | |

## 2. Các biến của inventory_summary; bảng chạy tay trên 6 sản phẩm

| Sản phẩm | Giá (đồng) | Tồn kho | Trạng thái các biến sau lượt duyệt |
|---|---:|---:|---|
| SP01 | 259.000 | 12 | |
| SP02 | 1.490.000 | 3 | |
| SP03 | 99.000 | 0 | |
| SP04 | 99.000 | -2 | |
| SP05 | 0 | 40 | |
| SP06 | 459.000 | 5 | |

## 3. Vì sao restock_list được tạo bản sao; mã giả

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `is_valid` | | |
| `inventory_summary` | | |
| `restock_list` | | |
| `summary_message` | | |

## Nghiên cứu mở rộng

`tracemalloc` ghi nhận các vùng nhớ do Python cấp phát trong lúc theo dõi. Số đỉnh là mức lớn nhất trong khoảng chạy hàm. Script tạo dữ liệu đầu vào trước khi bật bộ đo để tập trung vào phần cấp phát khi tính toán.

`sys.getsizeof(products)` trả về kích thước trực tiếp của đối tượng list. Giá trị **1.624.056 byte** chưa tính các dict sản phẩm và các đối tượng mà chúng tham chiếu.

| Cách viết | Bộ nhớ đỉnh với 200.000 sản phẩm |
|---|---|
| `inventory_summary` | Chưa đo được vì hàm còn trong bộ khung |
| List trung gian | 6.884.000 byte |
| Biểu thức sinh | 456 byte |

Máy đo dùng Python 3.12.9 trên Windows 11 với bộ xử lý Intel64 Family 6 Model 186 Stepping 3.

List trung gian giữ các giá trị vừa tính cho đến khi cộng xong nên dùng O(n) bộ nhớ phụ trong trường hợp xấu nhất. Biểu thức sinh chuyển từng giá trị cho `sum` và không giữ cả dãy nên dùng O(1) bộ nhớ phụ khi xem kích thước mỗi giá trị là cố định. Hai cách đều cho cùng tổng trong lần chạy này.

Nguồn đã đọc:

1. [Python tracemalloc](https://docs.python.org/3.12/library/tracemalloc.html#tracemalloc.get_traced_memory)
2. [Python sys.getsizeof](https://docs.python.org/3.12/library/sys.html#sys.getsizeof)

Hai cách list và biểu thức sinh đo cùng phép tính giá trị tồn kho. Dòng `inventory_summary` đo cả bản tóm tắt. Sau khi hoàn thành hàm, chạy `python nghien_cuu.py` để tự kiểm chứng và bổ sung kết quả.
