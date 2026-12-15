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
        """Thêm một bài vào cuối danh sách phát."""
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
        """Chèn một bài mới ngay sau bài có mã after_code."""
        after_code = after_code.strip().upper()
        code = code.strip().upper()
        title = title.strip()

        # Kiểm tra mã trùng trước khi tìm bài mốc.
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                return f"Bài {code} đã có trong danh sách phát."
            current = current.next

        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == after_code:
                new_node = Node(f"{code} - {title}")

                # Nối node mới với phần sau trước, rồi mới nối bài mốc.
                new_node.next = current.next
                current.next = new_node

                if current is self.tail:
                    self.tail = new_node

                self.size += 1
                return f"Đã chèn: {new_node.value} (sau {after_code})"
            current = current.next

        return f"Không tìm thấy bài {after_code} để chèn sau."

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát."""
        code = code.strip().upper()

        previous = None
        current = self.head

        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                if current is self.head:
                    return f"Bài {code} đã ở đầu danh sách phát."

                # Bỏ node hiện tại khỏi vị trí cũ.
                previous.next = current.next

                if current is self.tail:
                    self.tail = previous

                # Nối chính node đó vào đầu danh sách.
                current.next = self.head
                self.head = current

                return f"Đã đưa lên đầu: {current.value}"

            previous = current
            current = current.next
