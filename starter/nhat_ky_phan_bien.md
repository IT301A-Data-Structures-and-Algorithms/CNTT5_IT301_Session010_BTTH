# Nhật ký phản biện `ai_phong_thi.py`

Trạng thái ban đầu: `python -m pytest -q test_ai_phong_thi.py` → `4 passed`. Bốn test của AI chỉ thử trường hợp dễ: hàng chờ có người, nhật ký còn chỗ, hàng chờ ngắn, và chỉ kiểm tra "có mặt" (`"MAT DIEN" in room.log`) chứ không kiểm tra thứ tự hay trạng thái sau khi gọi.

Với mỗi hàm em thử ba trường hợp của đề (hàng chờ rỗng, nhật ký đã đầy, hàng chờ rất dài) và đối chiếu với bảng lỗi thường gặp Session 09, Lesson 04 (ghi nhầm phía của deque, "xem" mà lại lấy ra, dùng `list.pop(0)` trong vòng lặp, quên hàng rỗng).

## 1. Tổng hợp quyết định

| Hàm | Bản AI | Lỗi | Loại lỗi | Quyết định |
| --- | --- | --- | --- | --- |
| `note(room, text)` | `room.log.appendleft(text)` | Ghi vào phía **cũ** (trái). Nhiều dòng thì sai thứ tự; nhật ký đầy thì `deque(maxlen)` bỏ phần tử ở phía đối diện, tức là **dòng mới nhất** bên phải bị mất | Kết quả | **Sửa**: `room.log.append(text)` |
| `peek_next(room)` | `return room.waiting.popleft()` nếu hàng có người | "Xem" mà **lấy luôn** thí sinh ra khỏi hàng chờ: gọi hai lần ra hai người khác nhau, thí sinh đầu hàng mất chỗ | Kết quả | **Sửa**: `return room.waiting[0]` (hàng rỗng vẫn trả `None`) |
| `move_all_to_backup(room)` | chép sang list, `while queue: moved.append(queue.pop(0))` | Kết quả đúng nhưng mỗi `pop(0)` dời cả list: tổng (n−1)+…+1 = n(n−1)/2 → **O(n²)** | Thời gian | **Sửa**: `moved = list(room.waiting)`; `room.waiting.clear()` → O(n) |
| `waiting_position(room, code)` | duyệt `enumerate(room.waiting)`, trả `index + 1`, không có trả `None` | Không thấy lỗi: đúng ở đầu, cuối, mã không có, hàng rỗng; không đổi hàng chờ. O(n) là tối thiểu vì phải tìm | — | **Giữ** |

## 2. Chi tiết từng hàm

### `note` — SỬA

- Hàng chờ rỗng: không liên quan (hàm chỉ ghi nhật ký).
- Nhật ký đầy: `log_size = 3`, log đang `["DEN HV2001", "DEN HV2002", "DEN HV2003"]`, gọi `note(room, "MAT MANG")`.
  - Cần: `["DEN HV2002", "DEN HV2003", "MAT MANG"]` (bỏ dòng cũ nhất).
  - Bản AI cho: `["MAT MANG", "DEN HV2001", "DEN HV2002"]` — dòng sự cố nằm ở phía cũ và `DEN HV2003` (dòng mới nhất) bị mất. Màn hình giám thị đọc `recent_log` sẽ không thấy sự cố ở đầu.
- Ghi hai dòng vào nhật ký rỗng: cần `["MAT DIEN", "CO DIEN LAI"]`, bản AI cho ngược lại.
- Test: `test_em_note_nhieu_dong_dung_thu_tu_cu_truoc_moi_sau`, `test_em_note_khi_nhat_ky_day_bo_dong_cu_nhat` (kiểm tra cả thứ tự bằng `list(room.log)`). Cả hai **đỏ** với bản AI, **xanh** sau khi sửa.

### `peek_next` — SỬA

- Hàng chờ rỗng: bản AI trả `None` đúng (có kiểm tra `len > 0`). Test `test_em_peek_next_hang_rong` xanh cả trước và sau.
- Hàng có người: `["HV2001", "HV2002"]`, gọi `peek_next` hai lần.
  - Cần: `"HV2001"`, `"HV2001"`, hàng chờ không đổi.
  - Bản AI: `"HV2001"` rồi `"HV2002"`, hàng chờ còn `["HV2002"]` → HV2001 biến mất khỏi hàng mà không vào phòng.
- Test: `test_em_peek_next_khong_lay_thi_sinh_ra` **đỏ** với bản AI (`assert 'HV2002' == 'HV2001'`), xanh sau khi sửa. Thêm `test_em_peek_next_khong_ghi_nhat_ky` để chắc bản sửa không ghi gì.

### `move_all_to_backup` — SỬA (lỗi thời gian)

- Hàng rỗng: trả `[]`, hàng vẫn rỗng — đúng cả trước và sau (`test_em_move_all_hang_rong`).
- Hàng dài 5 000 người: thứ tự đúng, hàng về rỗng (`test_em_move_all_hang_dai_dung_thu_tu`) — **test kết quả không bắt được lỗi**, vì lỗi nằm ở thời gian. Phải đo bằng `do_thoi_gian.py`.

Số đo (`python do_thoi_gian.py`, `timeit`, mỗi n lấy giá trị nhỏ nhất của 3 lần, Python 3.14, Windows 11):

| n | Trước khi sửa (giây) | tỉ lệ | Sau khi sửa (giây) | tỉ lệ |
| ---: | ---: | ---: | ---: | ---: |
| 25 000 | 0.02812 | – | 0.00021 | – |
| 50 000 | 0.11560 | ×4.11 | 0.00045 | ×2.16 |
| 100 000 | 0.47225 | ×4.09 | 0.00108 | ×2.40 |

Nhận xét: trước khi sửa, n gấp đôi thì thời gian gấp ≈ 4 → O(n²); n tăng 4 lần (25 000 → 100 000) thì thời gian gấp ≈ 17. Sau khi sửa, n gấp đôi thì gấp ≈ 2 → O(n); ở n = 100 000 nhanh hơn khoảng 440 lần. (Số đo dao động theo máy, nhưng tỉ lệ ×4 / ×2 lặp lại ổn định.)

### `waiting_position` — GIỮ

- Hàng rỗng → `None`; người đầu hàng → `1`; người cuối → `n`; mã không có → `None`; hàng chờ không đổi sau khi gọi.
- Test: `test_em_waiting_position_dau_cuoi_va_khong_co` xanh với cả bản AI → không có bằng chứng sai, nên giữ nguyên.
- Thời gian O(n): phải duyệt để tìm, `deque` không tra theo giá trị nhanh hơn được; không có `list.pop(0)` hay chép thừa.

## 3. Kết quả cuối

```text
$ python -m pytest -q test_ai_phong_thi.py      # bản AI gốc
3 failed, 9 passed
$ python -m pytest -q test_ai_phong_thi.py      # sau khi sửa
12 passed
$ python -m pytest -q test_phong_thi.py
8 passed
```

## 4. Dùng AI ở Phần C

Có dùng trợ lý AI (Claude Code) ở phần này.

- Câu lệnh đã gửi: "tạo 2 folder tương ứng với 2 file bài tập có đề mà tôi đã tạo sau đó hoàn thiện nó".
- Chỗ em không đồng ý / phải tự kiểm tra lại: _(em tự bổ sung sau khi đọc lại bài)_.
