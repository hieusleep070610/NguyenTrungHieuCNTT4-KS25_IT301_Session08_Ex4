"""Chương trình menu dòng lệnh lịch sử xem Galaxy Play. Chạy: python main.py"""
from lich_su_xem import MAX_ITEMS, check_title, make_history, watch, undo_last, import_old


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    history = make_history()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                order = input("1. Mới nhất trước  2. Cũ nhất trước\nChọn thứ tự: ").strip()
                match order:
                    case "1":
                        print(history.to_text_backward())
                        print(f"{history.size} mục")
                    case "2":
                        print(history.to_text())
                        print(f"{history.size} mục")
                    case _:
                        print("Lựa chọn không hợp lệ.")
            case "2":
                text = input("Tên phim: ")
                title = text.strip()
                if not title or len(title) > 40:
                    print("Lỗi: Tên phim phải có từ 1 đến 40 ký tự")
                    continue
                title, removed_title = watch(history, title)
                print(f"Đã ghi {title} vào lịch sử.")
                if removed_title is not None:
                    print(f"Đã bỏ mục cũ nhất: {removed_title}.")
            case "3":
                if history.size == 0:
                    print("Lỗi: Lịch sử xem đang trống")
                    continue
                title = undo_last(history)
                print(f"Đã xóa {title} khỏi lịch sử.")
            case "4":
                text = input("Tên phim cũ: ")
                title = text.strip()
                if not title or len(title) > 40:
                    print("Lỗi: Tên phim phải có từ 1 đến 40 ký tự")
                    continue
                if history.size >= MAX_ITEMS:
                    print("Lỗi: Lịch sử đã đủ 6 mục, không nhập thêm mục cũ")
                    continue
                title = import_old(history, title)
                print(f"Đã nhập {title} vào đầu lịch sử.")
            case "5":
                print("Hẹn gặp lại trên Galaxy Play!")
                return
            case _:
                if choice.isdigit():
                    print("Lựa chọn không hợp lệ.")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
