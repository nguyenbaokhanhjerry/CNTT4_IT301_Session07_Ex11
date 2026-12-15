"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()

        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                return f"Bài {code} đã có trong danh sách phát."
            current = current.next

        new_node = Node(f"{code} - {title}")

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {new_node.value}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        after_code = after_code.strip().upper()
        code = code.strip().upper()
        title = title.strip()

        # Kiểm tra mã bài đã tồn tại chưa
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                return f"Bài {code} đã có trong danh sách phát."
            current = current.next

        # Tìm bài mốc
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == after_code:
                new_node = Node(f"{code} - {title}")

                # Nối node mới với node phía sau trước
                new_node.next = current.next
                current.next = new_node

                # Nếu chèn sau node cuối thì cập nhật tail
                if current == self.tail:
                    self.tail = new_node

                self.size += 1
                return f"Đã chèn: {new_node.value} (sau {after_code})"

            current = current.next

        return f"Không tìm thấy bài {after_code} để chèn sau."

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        code = code.strip().upper()

        previous = None
        current = self.head

        while current is not None:
            if current.value.split(" - ", 1)[0] == code:

                if current == self.head:
                    return f"Bài {code} đã ở đầu danh sách phát."

                # Gỡ node khỏi vị trí cũ
                previous.next = current.next

                # Nếu node cần di chuyển là node cuối
                if current == self.tail:
                    self.tail = previous

                # Đưa node lên đầu danh sách
                current.next = self.head
                self.head = current

                return f"Đã đưa lên đầu: {current.value}"

            previous = current
            current = current.next

        return f"Không tìm thấy bài {code} trong danh sách phát."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        lines = []
        current = self.head
        count = 1

        while current is not None:
            lines.append(f"{count}. {current.value}")
            count += 1
            current = current.next

        if len(lines) == 0:
            return ["Danh sách phát đang trống."]

        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
