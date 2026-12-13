"""Phòng thi trực tuyến Rikkei Learn: hàng chờ, danh sách đang thi và nhật ký giới hạn.

- room.waiting: deque, đầu hàng ở bên trái.
- room.in_room: list mã đang thi, theo thứ tự vào phòng (tối đa capacity người).
- room.log: deque(maxlen=log_size), dòng cũ ở trái, dòng mới ở phải; đầy thì tự bỏ dòng cũ nhất.
Mỗi dòng nhật ký có dạng "<VIỆC> <mã>" với VIỆC là DEN, VAO, LAI hoặc NOP.
"""
from collections import deque
from itertools import islice


class ExamRoom:
    """Có sẵn. Không sửa lớp này."""

    def __init__(self, capacity, log_size=5):
        self.capacity = capacity
        self.waiting = deque()
        self.in_room = []
        self.log = deque(maxlen=log_size)


def arrive(room, code):
    """Thí sinh đến: vào cuối hàng chờ, ghi "DEN <code>". O(1), không duyệt hàng chờ."""
    room.waiting.append(code)  # cuối hàng là bên phải
    room.log.append(f"DEN {code}")  # dòng mới ghi bên phải; log đầy thì deque tự bỏ dòng cũ nhất


def admit(room):
    """Mở cửa: lấy từ đầu hàng chờ cho tới khi đủ capacity người đang thi hoặc hết hàng.
    Trả về list mã vừa vào phòng, theo thứ tự vào; mỗi người ghi "VAO <code>". Mỗi người O(1)."""
    entered = []
    # Dừng khi phòng đã đủ chỗ hoặc hàng chờ rỗng (kiểm tra cả hai trước mỗi lần lấy)
    while len(room.in_room) < room.capacity and room.waiting:
        code = room.waiting.popleft()  # đầu hàng bên trái: popleft O(1), không phải dời phần tử như list
        room.in_room.append(code)
        room.log.append(f"VAO {code}")
        entered.append(code)
    return entered


def rejoin(room, code):
    """Thí sinh đang thi rớt mạng: rời phòng, vào ĐẦU hàng chờ, ghi "LAI <code>", trả True.
    Không đang thi (kể cả đang chờ, hay mã lạ): trả False, không đổi gì, không ghi."""
    if code not in room.in_room:  # in_room chỉ có tối đa capacity phần tử nên dùng in được
        return False
    room.in_room.remove(code)
    room.waiting.appendleft(code)  # vào đầu hàng để được vào lại sớm nhất: appendleft O(1)
    room.log.append(f"LAI {code}")
    return True


def finish(room, code):
    """Thí sinh đang thi nộp bài: rời phòng, ghi "NOP <code>", trả True. Không đang thi: False, không ghi."""
    if code not in room.in_room:
        return False
    room.in_room.remove(code)
    room.log.append(f"NOP {code}")
    return True


def recent_log(room, k):
    """Tối đa k dòng nhật ký mới nhất, dòng mới nhất đứng trước. Không làm đổi nhật ký."""
    # reversed(deque) đi từ phải (mới nhất) sang trái mà không sửa deque; islice lấy tối đa k dòng
    return list(islice(reversed(room.log), k))


# Phần B: Big-O thời gian, n là số thí sinh trong hàng chờ.
ANSWERS = {
    # deque là danh sách liên kết đôi các khối: thêm ở đầu chỉ sửa đầu trái, không dời phần tử nào
    "appendleft_deque": "O(1)",
    # list là mảng liền: insert(0, ...) phải dời cả n phần tử sang phải một ô
    "insert0_list": "O(n)",
    # lấy hết n người, lần lấy thứ i dời n - i phần tử: (n-1) + (n-2) + ... + 0 = n(n-1)/2
    "pop0_all_list": "O(n²)",
}


if __name__ == "__main__":
    room = ExamRoom(capacity=2, log_size=4)
    for code in ("HV2001", "HV2002", "HV2003"):
        arrive(room, code)
    print(f"vào phòng: {admit(room)} | chờ: {list(room.waiting)}")
    print(f"HV2002 rớt mạng: {rejoin(room, 'HV2002')} | chờ: {list(room.waiting)} | đang thi: {room.in_room}")
    print(f"vào phòng: {admit(room)} | nộp HV2001: {finish(room, 'HV2001')} | nộp HV9999: {finish(room, 'HV9999')}")
    print(f"HV2003 rớt mạng: {rejoin(room, 'HV2003')} | vào phòng: {admit(room)} | đang thi: {room.in_room}")
    print(f"nhật ký mới nhất: {recent_log(room, 2)}")
    print(f"cả nhật ký: {recent_log(room, 10)}")
