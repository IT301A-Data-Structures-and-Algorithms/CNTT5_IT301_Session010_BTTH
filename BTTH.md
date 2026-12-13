Môn IT-301 · Session 10 · Thời gian: 60–90 phút · Tầng: Bắt buộc · Mức AI: Phần A, B là AI-0 (không dùng AI); Phần C là AI-2 (phản biện mã AI, ghi nhật ký)

**Starter:** tải `IT301_S10_thuc_hanh_ve_nha_starter.zip` ở link bài mẫu, giải nén và làm trong thư mục `starter/`.

## 1. Mục tiêu bài tập

- Vận dụng tổng hợp Session 01–10: hàng đợi thêm ở cả hai đầu bằng `collections.deque`, nhật ký giới hạn bằng `deque(maxlen=...)` (Session 09), chi phí `list.pop(0)` và `insert(0, ...)` (Session 05, 09), test pytest cho trường hợp biên (Session 04, 08, 10), Big-O thời gian (Session 01).
- Viết năm thao tác của một phòng thi, mỗi thao tác giữ đúng hàng chờ, danh sách đang thi và nhật ký.
- Đọc một module do AI viết mà test của AI đều xanh, tìm trường hợp làm nó sai (kể cả lỗi chỉ lộ ra khi dữ liệu lớn), chứng minh bằng test hoặc số đo, sửa và ghi nhật ký giữ – sửa – loại bỏ.

## 2. Mô tả bối cảnh và yêu cầu bài toán (Input / Output)

**Bối cảnh.** Kỳ thi thử cuối khóa trên Rikkei Learn chia thí sinh vào các phòng thi trực tuyến, mỗi phòng có số chỗ giới hạn. Thí sinh đến thì xếp hàng chờ; giám thị mở cửa thì thí sinh đứng đầu hàng lần lượt vào phòng cho tới khi đủ chỗ. Thí sinh đang thi mà rớt mạng thì rời phòng và được xếp lại **đầu** hàng chờ để vào lại sớm nhất. Thí sinh nộp bài thì rời phòng. Màn hình giám thị chỉ hiện vài dòng nhật ký gần nhất, nên nhật ký chỉ giữ một số dòng cố định.

**Dữ liệu.** Tệp `starter/phong_thi.py` cho sẵn lớp `ExamRoom(capacity, log_size=5)` với bốn thuộc tính: `capacity` (số chỗ), `waiting` (một `deque`, đầu hàng ở bên trái), `in_room` (list mã đang thi, theo thứ tự vào phòng), `log` (một `deque(maxlen=log_size)`, dòng cũ ở trái, dòng mới ở phải). Mã thí sinh dạng `HV` + 4 chữ số. Mỗi dòng nhật ký là một chuỗi `"<VIỆC> <mã>"` với VIỆC là `DEN`, `VAO`, `LAI` hoặc `NOP`.

### Phần A (AI-0, khoảng 40 phút): năm thao tác của phòng thi

| Hàm | Đầu vào | Đầu ra |
| --- | --- | --- |
| `arrive(room, code)` | phòng, mã | Không trả gì; `code` vào cuối hàng chờ; ghi `"DEN <code>"`. O(1) |
| `admit(room)` | phòng | list mã vừa vào phòng, theo thứ tự vào. Lấy từ đầu hàng chờ cho tới khi phòng đủ `capacity` người đang thi hoặc hàng chờ hết; mỗi người vào ghi `"VAO <code>"`. Mỗi người O(1) |
| `rejoin(room, code)` | phòng, mã | `True` nếu `code` đang thi: rời phòng, vào **đầu** hàng chờ, ghi `"LAI <code>"`. `code` không đang thi (kể cả đang chờ): `False`, không đổi gì, không ghi |
| `finish(room, code)` | phòng, mã | `True` nếu `code` đang thi: rời phòng, ghi `"NOP <code>"`. Không đang thi: `False`, không ghi |
| `recent_log(room, k)` | phòng, số nguyên k ≥ 0 | list tối đa k dòng nhật ký mới nhất, dòng mới nhất đứng trước. Không làm đổi nhật ký |

Mọi dòng nhật ký ghi vào phía mới (bên phải) của `room.log`; nhật ký đầy thì `deque` tự bỏ dòng cũ nhất.

**Ví dụ đầu vào và đầu ra.** `room = ExamRoom(capacity=2, log_size=4)`, rồi `arrive` lần lượt HV2001, HV2002, HV2003. Lệnh chạy nối tiếp:

| Lệnh | Kết quả trả về | `waiting` sau lệnh | `in_room` sau lệnh | `log` sau lệnh (cũ trước) |
| --- | --- | --- | --- | --- |
| (sau 3 lần `arrive`) |  | `HV2001, HV2002, HV2003` | `[]` | `DEN HV2001, DEN HV2002, DEN HV2003` |
| `admit(room)` | `["HV2001", "HV2002"]` | `HV2003` | `HV2001, HV2002` | `DEN HV2002, DEN HV2003, VAO HV2001, VAO HV2002` |
| `rejoin(room, "HV2002")` | `True` | `HV2002, HV2003` | `HV2001` | `DEN HV2003, VAO HV2001, VAO HV2002, LAI HV2002` |
| `admit(room)` | `["HV2002"]` | `HV2003` | `HV2001, HV2002` | `VAO HV2001, VAO HV2002, LAI HV2002, VAO HV2002` |
| `finish(room, "HV2001")` | `True` | `HV2003` | `HV2002` | `VAO HV2002, LAI HV2002, VAO HV2002, NOP HV2001` |
| `finish(room, "HV9999")` | `False` | không đổi | không đổi | không đổi |
| `rejoin(room, "HV2003")` | `False` | không đổi | không đổi | không đổi |
| `admit(room)` | `["HV2003"]` | rỗng | `HV2002, HV2003` | `LAI HV2002, VAO HV2002, NOP HV2001, VAO HV2003` |
| `recent_log(room, 2)` | `["VAO HV2003", "NOP HV2001"]` | không đổi | không đổi | không đổi |

Lệnh `python phong_thi.py` chạy đúng ví dụ này; khi làm xong Phần A, kết quả là:

```text
vào phòng: ['HV2001', 'HV2002'] | chờ: ['HV2003']
HV2002 rớt mạng: True | chờ: ['HV2002', 'HV2003'] | đang thi: ['HV2001']
vào phòng: ['HV2002'] | nộp HV2001: True | nộp HV9999: False
HV2003 rớt mạng: False | vào phòng: ['HV2003'] | đang thi: ['HV2002', 'HV2003']
nhật ký mới nhất: ['VAO HV2003', 'NOP HV2001']
cả nhật ký: ['VAO HV2003', 'NOP HV2001', 'VAO HV2002', 'LAI HV2002']
```

### Phần B (AI-0, khoảng 10 phút): Big-O

Điền bảng `ANSWERS` cuối tệp `starter/phong_thi.py`, n là số thí sinh trong hàng chờ: Big-O thời gian của việc đưa một thí sinh vào đầu hàng chờ bằng `room.waiting.appendleft(code)`; của việc đưa vào đầu nếu hàng chờ là list Python, dùng `insert(0, code)`; và của việc lấy hết n thí sinh nếu hàng chờ là list Python, mỗi lần lấy bằng `pop(0)`.

### Phần C (AI-2, khoảng 35 phút): phản biện bốn hàm do AI viết

Tệp `starter/ai_phong_thi.py` có bốn hàm một bạn nhờ trợ lý AI viết, dùng chung lớp `ExamRoom`: `note(room, text)` (ghi một dòng sự cố vào nhật ký), `peek_next(room)` (xem thí sinh đứng đầu hàng chờ, hàng rỗng trả `None`), `move_all_to_backup(room)` (phòng gặp sự cố: chuyển cả hàng chờ sang phòng dự bị, trả list mã theo thứ tự hàng), `waiting_position(room, code)` (vị trí trong hàng chờ, đếm từ 1). AI nhắn: chạy `test_ai_phong_thi.py` đều xanh. Lệnh `python -m pytest -q test_ai_phong_thi.py` ra `4 passed` thật. Phần C không cần làm xong Phần A trước: các hàm của AI chỉ dùng lớp `ExamRoom` có sẵn.

1. Với từng hàm, nghĩ các trường hợp: hàng chờ rỗng, nhật ký đã đầy, hàng chờ rất dài. Đối chiếu với bảng lỗi thường gặp của Session 09, Lesson 04.
2. Với mỗi trường hợp em cho là AI làm sai về kết quả, viết một test tên bắt đầu bằng `test_em_` vào cuối `starter/test_ai_phong_thi.py`, chạy để thấy nó đỏ với bản của AI. Với test về nhật ký, kiểm tra cả thứ tự các dòng (`list(room.log)`), không chỉ kiểm tra dòng có mặt.
3. Với trường hợp em cho là AI làm sai về thời gian, tự viết một tệp đo bằng `timeit` theo mẫu `do_thoi_gian.py` của lab Session 10 (n = 25 000, 50 000, 100 000), chép bảng số đo trước và sau khi sửa vào nhật ký.
4. Quyết định giữ, sửa hay loại bỏ từng hàm; sửa trực tiếp trong `ai_phong_thi.py`; chạy lại đến khi mọi test xanh.
5. Ghi `starter/nhat_ky_phan_bien.md` (mẫu có sẵn). Được dùng AI ở phần này; nếu dùng, ghi câu lệnh đã gửi và chỗ em không đồng ý vào cuối nhật ký.

## 3. Quy định kỹ thuật

- Python 3.10 trở lên, pytest như Session 04; chạy trong thư mục `starter/`.
- Không sửa lớp `ExamRoom` và tên, tham số của các hàm. Hàng chờ là `room.waiting`, nhật ký là `room.log`: không thay bằng list Python, không dùng `list.pop(0)`, `list.insert(0, ...)`, không dùng module `queue`.
- `arrive` không được duyệt hàng chờ; `admit` mỗi người O(1). Tìm trong `room.in_room` bằng `in`, `remove` được phép (phòng chỉ có `capacity` chỗ).
- Big-O ghi dạng chuỗi `"O(1)"`, `"O(n)"`, `"O(n²)"` (hoặc `"O(n^2)"`).
- Kiểm tra Phần A, B bằng `python -m pytest -q test_phong_thi.py`; khi chưa làm gì, kết quả là `8 failed`. Test có sẵn chưa thử hết các trường hợp biên; giảng viên chấm thêm bằng bộ kiểm tra riêng cho cả Phần A và bản `ai_phong_thi.py` em đã sửa, có cả phép đo thời gian khi n tăng gấp 4.

## 5. Nộp bài

Nén thư mục `starter/` (gồm `phong_thi.py`, `ai_phong_thi.py`, `test_ai_phong_thi.py` đã thêm test, tệp đo thời gian của em, `nhat_ky_phan_bien.md`) và nộp trên LMS trước buổi Session 11.