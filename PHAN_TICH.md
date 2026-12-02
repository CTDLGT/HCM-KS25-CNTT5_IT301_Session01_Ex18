# Phân tích và thiết kế: báo cáo tồn kho cuối ngày

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_valid` | | | |
| `inventory_summary` | | | |
| `restock_list` | | | |
| `summary_message` | | | |

## 2. Các biến của inventory_summary; bảng chạy tay trên 6 sản phẩm

| Sản phẩm | (các biến của bạn) |
|---|---|
| SP01 | |

## 3. Vì sao restock_list được tạo bản sao; mã giả

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| | | |

## Nghiên cứu mở rộng

tracemalloc và sys.getsizeof:

| Cách viết | Bộ nhớ đỉnh với 200.000 sản phẩm |
|---|---|
| inventory_summary | |
| list trung gian | |
| biểu thức sinh | |

Phiên bản Python và máy đo:

Giải thích bằng Big-O bộ nhớ phụ:

Nguồn đã đọc:

1. [Python tracemalloc](https://docs.python.org/3.12/library/tracemalloc.html#tracemalloc.get_traced_memory)
2. [Python sys.getsizeof](https://docs.python.org/3.12/library/sys.html#sys.getsizeof)

Script đo bộ nhớ có hỗ trợ AI trong phạm vi nghiên cứu AI-1. Hai cách list và biểu thức sinh đo cùng phép tính giá trị tồn kho. Dòng `inventory_summary` đo cả bản tóm tắt và chỉ có kết quả sau khi hoàn thành hàm. Chạy `python nghien_cuu.py` để tự kiểm chứng và điền bảng.
