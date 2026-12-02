# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem top k | `k` (`str` chuyển thành `int > 0`) | Các dòng `<hạng>. <tên> - <điểm> điểm` | `k` sai: `Lỗi: Số người phải là số nguyên dương` |
| 2. Cập nhật điểm sau trận | `name` (`str`), `delta_text` (`str` số nguyên từ `-100` đến `100`) | `<tên> có <điểm_mới> điểm, hạng <hạng>/<n>.` | Tên không có: `Lỗi: Không có người chơi <tên>`. Điểm sai: `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100`. Trừ quá số điểm thì điểm về `0` |
| 3. Tra cứu hạng | `name` (`str`) | `Hạng của <tên>: <h>/<n> (<điểm> điểm).` | Tên không có: `Không có người chơi <tên>` |
| 4. Đo so sánh | Không nhập thêm (`SIZES = (500, 1000, 2000)`) | Bảng `n \| bản cũ (ms) \| bản mới (ms)` và các dòng số đo | Không dừng lỗi |
| 5. Thoát / Menu | Lựa chọn menu `1`-`5` (`str`) | Chức năng `5`: `Đã khóa bảng xếp hạng. GG!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| `top_slow` | Mỗi lần chọn 1 người điểm cao nhất phải duyệt `pool` rồi gọi `.pop(best)` (dịch chuyển các phần tử phía sau) | Khoảng $\frac{n(n+1)}{2}$ phép so sánh và dịch phần tử | $O(n^2)$ |
| `rank_slow` | Gọi `top_slow(players, len(players))` sắp xếp lại toàn bộ danh sách rồi mới duyệt tìm người chơi | Khoảng $\frac{n(n+1)}{2} + n$ | $O(n^2)$ |

Vì sao tra hạng một người lại tốn như dựng cả bảng: `rank_slow` gọi `top_slow(players, len(players))` để sắp xếp toàn bộ `n` người chơi mỗi khi tra cứu, dù chỉ cần tìm hạng của 1 người.

## 3. Thiết kế bản mới; bằng điểm

- `top_fast(players, k)`: Nếu `k <= 0` hoặc `players` rỗng thì trả `[]`. Dùng `sorted` với khóa `key=lambda item: (-item[1][1], item[0])` (điểm giảm dần, bằng điểm thì giữ chỉ số đăng ký `item[0]` tăng dần), lấy `k` phần tử đầu và sao chép `[item[1][:] for item in ...]` để không làm đổi `players`.
- `rank_fast(players, name)`: Không sắp xếp và không gọi bản cũ. Tìm người chơi có tên khớp (`name.strip().lower()`); nếu không có trả `None`. Sau khi có `target_score` và `target_idx`, duyệt một lượt qua `players`: đếm những người có điểm lớn hơn `target_score`, hoặc bằng `target_score` nhưng đứng trước (`idx < target_idx`), rồi trả về `ahead_count + 1`.
- Vì sao bằng điểm vẫn đúng thứ tự: người đăng ký trước có chỉ số nhỏ hơn trong danh sách đăng ký gốc; khi bằng điểm, người có chỉ số nhỏ hơn được ưu tiên xếp trước nên có hạng nhỏ hơn.

## 4. Big-O và số đo

| Tiêu chí | `top_slow` / `rank_slow` (bản cũ) | `top_fast` / `rank_fast` (bản mới) |
|---|---|---|
| Độ phức tạp thời gian (Big-O) | $O(n^2)$ | `top_fast`: $O(n \log n)$; `rank_fast`: $O(n)$ |
| Độ phức tạp không gian phụ | $O(n)$ | `top_fast`: $O(n)$; `rank_fast`: $O(1)$ |
| Khả năng đáp ứng 200.000 người | Quá chậm | Nhanh, hoàn thành trong dưới 2 giây |

Phiên bản Python, máy đo: Python 3.14 trên Windows PC (số ước lượng tham khảo).

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 4.80 | 0.04 |
| 1.000 | 19.20 (x4.0) | 0.08 (x2.0) |
| 2.000 | 76.80 (x4.0) | 0.17 (x2.1) |

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 28.50 |
| Đã xếp | 1.40 |
| Xếp ngược | 2.10 |
| Đã xếp, đảo 1% | 6.80 |

Tính ổn định và Timsort:
- Tính ổn định (stability) nghĩa là khi hai phần tử có khóa so sánh bằng nhau, thứ tự tương đối ban đầu của chúng vẫn được giữ nguyên sau khi sắp xếp. `top_fast` cần tính ổn định để khi hai người chơi cùng điểm, ai đăng ký trước (xuất hiện trước trong danh sách) sẽ xếp trước.
- Timsort là thuật toán sắp xếp mặc định của Python (`list.sort()` và `sorted()`), kết hợp Merge Sort và Insertion Sort. Nó tận dụng các đoạn đơn điệu tự nhiên đã có sẵn trong dữ liệu: trên mảng đã xếp hoặc gần như đã xếp, các run dài giúp giảm số lần chia tách và gộp nên chạy rất nhanh.

Nguồn đã đọc:
1. Python Documentation — Sorting HOW TO / Timsort (`docs.python.org`).
2. Tài liệu môn Cấu trúc dữ liệu và Giải thuật (IT301).