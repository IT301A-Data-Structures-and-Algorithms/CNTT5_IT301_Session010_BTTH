"""Test của trợ lý AI cho ai_phong_thi.py (4 test đầu), cộng các test em viết thêm (tên bắt đầu test_em_).
Chạy: python -m pytest -q test_ai_phong_thi.py"""
from ai_phong_thi import ExamRoom, move_all_to_backup, note, peek_next, waiting_position


def make(*codes, log_size=5):
    room = ExamRoom(capacity=2, log_size=log_size)
    for code in codes:
        room.waiting.append(code)
    return room


# ----- 4 test của AI -----

def test_note():
    room = make()
    note(room, "MAT DIEN")
    assert "MAT DIEN" in room.log


def test_peek_next():
    room = make("HV2001", "HV2002")
    assert peek_next(room) == "HV2001"


def test_move_all_to_backup():
    room = make("HV2001", "HV2002", "HV2003")
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position():
    room = make("HV2001", "HV2002", "HV2003")
    assert waiting_position(room, "HV2002") == 2


# ----- Test em viết thêm -----

def test_em_note_nhieu_dong_dung_thu_tu_cu_truoc_moi_sau():
    room = make()
    note(room, "MAT DIEN")
    note(room, "CO DIEN LAI")
    # Dòng mới phải ở bên phải; bản AI dùng appendleft nên ra ["CO DIEN LAI", "MAT DIEN"]
    assert list(room.log) == ["MAT DIEN", "CO DIEN LAI"]


def test_em_note_khi_nhat_ky_day_bo_dong_cu_nhat():
    room = make(log_size=3)
    for line in ("DEN HV2001", "DEN HV2002", "DEN HV2003"):
        room.log.append(line)
    note(room, "MAT MANG")
    # Nhật ký đầy: phải bỏ dòng CŨ nhất (DEN HV2001) và giữ dòng sự cố vừa ghi.
    # Bản AI appendleft vào deque đầy làm deque bỏ dòng MỚI nhất ở bên phải (DEN HV2003).
    assert list(room.log) == ["DEN HV2002", "DEN HV2003", "MAT MANG"]


def test_em_peek_next_khong_lay_thi_sinh_ra():
    room = make("HV2001", "HV2002")
    assert peek_next(room) == "HV2001"
    assert peek_next(room) == "HV2001"  # xem hai lần vẫn là cùng một người
    assert list(room.waiting) == ["HV2001", "HV2002"]


def test_em_peek_next_hang_rong():
    room = make()
    assert peek_next(room) is None
    assert list(room.waiting) == []


def test_em_peek_next_khong_ghi_nhat_ky():
    room = make("HV2001")
    room.log.append("DEN HV2001")
    peek_next(room)
    assert list(room.log) == ["DEN HV2001"]


def test_em_move_all_hang_rong():
    room = make()
    assert move_all_to_backup(room) == []
    assert list(room.waiting) == []


def test_em_move_all_hang_dai_dung_thu_tu():
    codes = ["HV%04d" % k for k in range(5000)]
    room = make(*codes)
    assert move_all_to_backup(room) == codes
    assert list(room.waiting) == []


def test_em_waiting_position_dau_cuoi_va_khong_co():
    room = make("HV2001", "HV2002", "HV2003")
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None
    assert waiting_position(make(), "HV2001") is None
    assert list(room.waiting) == ["HV2001", "HV2002", "HV2003"]  # chỉ đọc, không đổi hàng
