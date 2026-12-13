"""Bốn hàm phụ trợ phòng thi do trợ lý AI viết, đã phản biện và sửa. Dùng chung lớp ExamRoom của phong_thi.py.

Quyết định (chi tiết trong nhat_ky_phan_bien.md):
- note: SỬA (appendleft ghi sai phía: sai thứ tự, nhật ký đầy thì mất dòng mới nhất).
- peek_next: SỬA (popleft lấy luôn thí sinh ra khỏi hàng; "xem" không được đổi hàng).
- move_all_to_backup: SỬA (list.pop(0) trong vòng lặp làm hàm O(n²)).
- waiting_position: GIỮ (đúng kết quả, O(n) là tối thiểu khi phải tìm trong hàng).
"""
from phong_thi import ExamRoom  # noqa: F401  (dùng chung lớp có sẵn, test import từ đây)


def note(room, text):
    """Ghi một dòng sự cố vào nhật ký (phía mới, bên phải). Nhật ký đầy thì deque tự bỏ dòng cũ nhất. O(1)."""
    # Bản AI: room.log.appendleft(text) -> dòng mới nằm bên trái (phía cũ);
    # với deque(maxlen) đầy, appendleft đẩy rơi phần tử bên PHẢI, tức là dòng mới nhất.
    room.log.append(text)


def peek_next(room):
    """Thí sinh đứng đầu hàng chờ, không lấy ra; hàng rỗng trả None. O(1)."""
    # Bản AI: room.waiting.popleft() -> xem xong thì thí sinh biến khỏi hàng chờ.
    if not room.waiting:
        return None
    return room.waiting[0]  # đầu hàng ở bên trái; đọc chỉ số 0 của deque là O(1)


def move_all_to_backup(room):
    """Phòng gặp sự cố: chuyển cả hàng chờ sang phòng dự bị, trả list mã theo thứ tự hàng; hàng chờ về rỗng. O(n)."""
    # Bản AI: chép sang list rồi while queue: moved.append(queue.pop(0)) -> mỗi pop(0) dời cả list: O(n²).
    moved = list(room.waiting)  # chép một lượt theo thứ tự trái -> phải: O(n)
    room.waiting.clear()
    return moved


def waiting_position(room, code):
    """Vị trí của code trong hàng chờ, đếm từ 1; không có trong hàng chờ trả None. O(n), chỉ đọc."""
    for index, waiting_code in enumerate(room.waiting):
        if waiting_code == code:
            return index + 1
    return None
