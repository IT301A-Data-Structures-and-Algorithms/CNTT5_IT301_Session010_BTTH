"""Đo thời gian move_all_to_backup: bản AI gốc (list.pop(0)) và bản đã sửa. Chạy: python do_thoi_gian.py

Với mỗi n, tạo phòng có n thí sinh trong hàng chờ, đo một lần chuyển hết (timeit, lấy giá trị nhỏ nhất của REPEAT lần).
Nếu hàm là O(n): n gấp đôi thì thời gian gấp khoảng 2. Nếu O(n²): gấp khoảng 4.
"""
import timeit

from ai_phong_thi import ExamRoom, move_all_to_backup

SIZES = [25_000, 50_000, 100_000]
REPEAT = 3


def move_all_to_backup_ban_ai(room):
    """Bản AI viết, chép nguyên văn để đo so sánh (không dùng trong bài)."""
    queue = list(room.waiting)
    moved = []
    while queue:
        moved.append(queue.pop(0))
    room.waiting.clear()
    return moved


def make_room(n):
    room = ExamRoom(capacity=30)
    room.waiting.extend("HV%06d" % k for k in range(n))
    return room


def measure(func, n):
    """Thời gian (giây) của một lần func(room) với hàng chờ n người; mỗi lần đo dựng phòng mới (setup không tính giờ)."""
    holder = {}

    def setup():
        holder["room"] = make_room(n)

    times = timeit.repeat(lambda: func(holder["room"]), setup=setup, number=1, repeat=REPEAT)
    return min(times)


def print_table(title, func):
    print(title)
    print(f"{'n':>8} | {'thời gian (s)':>13} | {'tỉ lệ so với n trước':>20}")
    previous = None
    for n in SIZES:
        seconds = measure(func, n)
        ratio = f"x{seconds / previous:.2f}" if previous else "-"
        print(f"{n:>8} | {seconds:>13.5f} | {ratio:>20}")
        previous = seconds
    print()


if __name__ == "__main__":
    print_table("TRƯỚC khi sửa (bản AI, list.pop(0)):", move_all_to_backup_ban_ai)
    print_table("SAU khi sửa (list(room.waiting) + clear):", move_all_to_backup)
