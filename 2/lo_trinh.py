"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    max_pos = len(route) + 1
    if type(pos) is not int or pos < 1 or pos > max_pos:
        raise ValueError(f"Vị trí phải từ 1 đến {max_pos}")

    clean_name = check_name(name)
    target_idx = pos - 1

    # Thêm một ô tạm ở cuối rồi dịch các phần tử từ cuối về target_idx sang phải
    route.append(None)
    shifts = 0
    idx = len(route) - 1
    while idx > target_idx:
        route[idx] = route[idx - 1]
        shifts += 1
        idx -= 1

    route[target_idx] = clean_name
    return shifts


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    length = len(route)
    if length == 0 or type(pos) is not int or pos < 1 or pos > length:
        raise ValueError(f"Vị trí phải từ 1 đến {length}")

    target_idx = pos - 1
    removed_name = route[target_idx]

    # Dịch các phần tử phía sau lên trước từng bước một
    shifts = 0
    idx = target_idx
    while idx < length - 1:
        route[idx] = route[idx + 1]
        shifts += 1
        idx += 1

    route.pop()
    return (removed_name, shifts)


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    if len(route) == 0:
        return 0

    left = i
    right = j
    swaps = 0
    while left < right:
        temp = route[left]
        route[left] = route[right]
        route[right] = temp
        swaps += 1
        left += 1
        right -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    if len(route) <= 1:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    length = len(route)
    if length == 0 or type(k) is not int or k < 1 or k > length:
        raise ValueError(f"Vị trí phải từ 1 đến {length}")

    if k == 1:
        return 0

    split_idx = k - 1
    swaps = 0
    swaps += reverse_range(route, 0, split_idx - 1)
    swaps += reverse_range(route, split_idx, length - 1)
    swaps += reverse_range(route, 0, length - 1)
    return swaps