"""Test Phần A, B. Chạy: python -m pytest -q test_phong_thi.py"""
import inspect

from phong_thi import ANSWERS, ExamRoom, admit, arrive, finish, recent_log, rejoin


def make(capacity, log_size, *codes):
    room = ExamRoom(capacity=capacity, log_size=log_size)
    for code in codes:
        arrive(room, code)
    return room


def test_arrive_cuoi_hang_va_ghi_nhat_ky():
    room = make(2, 5, "HV2001", "HV2002")
    assert list(room.waiting) == ["HV2001", "HV2002"]
    assert room.in_room == []
    assert list(room.log) == ["DEN HV2001", "DEN HV2002"]


def test_admit_du_cho_thi_dung():
    room = make(2, 4, "HV2001", "HV2002", "HV2003")
    assert admit(room) == ["HV2001", "HV2002"]
    assert list(room.waiting) == ["HV2003"] and room.in_room == ["HV2001", "HV2002"]
    # log_size = 4 nên DEN HV2001 bị đẩy ra; thứ tự cũ trước, mới sau
    assert list(room.log) == ["DEN HV2002", "DEN HV2003", "VAO HV2001", "VAO HV2002"]
    assert admit(room) == []  # phòng đã đủ chỗ: không ai vào, không ghi
    assert list(room.waiting) == ["HV2003"] and len(room.log) == 4


def test_admit_hang_cho_het_truoc():
    room = make(5, 5, "HV2001")
    assert admit(room) == ["HV2001"]
    assert admit(room) == []
    assert list(room.waiting) == [] and room.in_room == ["HV2001"]


def test_rejoin_ve_dau_hang():
    room = make(2, 4, "HV2001", "HV2002", "HV2003")
    admit(room)
    assert rejoin(room, "HV2002") is True
    assert list(room.waiting) == ["HV2002", "HV2003"] and room.in_room == ["HV2001"]
    assert list(room.log)[-1] == "LAI HV2002"
    assert admit(room) == ["HV2002"]


def test_rejoin_khong_dang_thi():
    room = make(1, 5, "HV2001", "HV2002")
    admit(room)
    before = (list(room.waiting), list(room.in_room), list(room.log))
    assert rejoin(room, "HV2002") is False  # đang chờ, không đang thi
    assert rejoin(room, "HV9999") is False
    assert (list(room.waiting), list(room.in_room), list(room.log)) == before


def test_finish():
    room = make(2, 5, "HV2001", "HV2002")
    admit(room)
    assert finish(room, "HV2001") is True
    assert room.in_room == ["HV2002"] and list(room.log)[-1] == "NOP HV2001"
    before = list(room.log)
    assert finish(room, "HV2001") is False and finish(room, "HV9999") is False
    assert list(room.log) == before


def test_recent_log_vi_du_de():
    room = make(2, 4, "HV2001", "HV2002", "HV2003")
    admit(room)
    rejoin(room, "HV2002")
    admit(room)
    finish(room, "HV2001")
    finish(room, "HV9999")
    rejoin(room, "HV2003")
    assert admit(room) == ["HV2003"]
    assert recent_log(room, 2) == ["VAO HV2003", "NOP HV2001"]
    assert recent_log(room, 0) == []
    assert recent_log(room, 10) == ["VAO HV2003", "NOP HV2001", "VAO HV2002", "LAI HV2002"]
    assert list(room.log) == ["LAI HV2002", "VAO HV2002", "NOP HV2001", "VAO HV2003"]  # không đổi


def test_big_o_va_khong_dung_list_pop0():
    assert ANSWERS["appendleft_deque"] == "O(1)"
    assert ANSWERS["insert0_list"] == "O(n)"
    assert ANSWERS["pop0_all_list"] in ("O(n²)", "O(n^2)")
    for func in (arrive, admit, rejoin, finish, recent_log):
        body = inspect.getsource(func)
        assert "pop(0)" not in body and "insert(0" not in body and "import queue" not in body
