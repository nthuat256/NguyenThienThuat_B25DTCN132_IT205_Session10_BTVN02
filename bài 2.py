"""
Input:
- Người dùng nhập lựa chọn menu
- Nhập tên bài hát
- Nhập vị trí chèn/xóa

Output:
- Hiển thị playlist
- Thông báo thêm/xóa thành công
- Thông báo lỗi nếu dữ liệu sai

- Sử dụng List để lưu bài hát.
- Dùng while True để tạo menu lặp.
- Dùng match-case để xử lý chức năng.
- Dùng:
    + append() : thêm cuối
    + insert() : chèn vị trí
    + remove() : xóa theo tên
    + pop()    : xóa theo vị trí
    + sort()   : sắp xếp
    + len()    : đếm số lượng
"""

playlist = []

while True:

    print("\n========== MENU ==========")
    print("1. Thêm bài hát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát")
    print("4. Sắp xếp / Trích xuất")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        continue

    choice = int(choice)

    match choice:

        case 1:

            print("\n----- THÊM BÀI HÁT -----")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí bất kỳ")

            add_choice = input("Nhập lựa chọn: ")

            if not add_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue

            add_choice = int(add_choice)

            song_name = input("Nhập tên bài hát: ")

            match add_choice:

                case 1:

                    playlist.append(song_name)

                    print(f"Đã thêm '{song_name}' vào playlist")
                    print(f"Số lượng bài hát hiện tại: {len(playlist)}")

                case 2:

                    index_input = input("Nhập vị trí muốn chèn: ")

                    if not index_input.isdigit():
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                        continue

                    index = int(index_input)

                    if 0 <= index <= len(playlist):

                        playlist.insert(index, song_name)

                        print(f"Đã chèn '{song_name}' vào vị trí {index}")
                        print(f"Số lượng bài hát hiện tại: {len(playlist)}")

                    else:
                        print("Vị trí không hợp lệ.")

                case _:
                    print("Lựa chọn không hợp lệ")

        case 2:

            if len(playlist) == 0:

                print("\nDanh sách phát hiện đang trống!")

            else:

                print("\n===== DANH SÁCH PHÁT =====")

                for index, song in enumerate(playlist, start=1):
                    print(f"{index}. {song}")

        case 3:

            if len(playlist) == 0:

                print("\nDanh sách phát hiện đang trống!")
                continue

            print("\n----- XÓA BÀI HÁT -----")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo vị trí")

            delete_choice = input("Nhập lựa chọn: ")

            if not delete_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue

            delete_choice = int(delete_choice)

            match delete_choice:

                case 1:

                    song_name = input("Nhập tên bài hát cần xóa: ")

                    if song_name in playlist:

                        playlist.remove(song_name)

                        print(f"Đã xóa bài hát '{song_name}' khỏi danh sách")

                    else:
                        print("Không tìm thấy bài hát trong danh sách phát.")

                case 2:

                    index_input = input("Nhập vị trí cần xóa: ")

                    if not index_input.isdigit():
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                        continue

                    index = int(index_input)

                    if 0 <= index < len(playlist):

                        deleted_song = playlist.pop(index)

                        print(f"Đã xóa bài hát '{deleted_song}' khỏi danh sách")

                    else:
                        print("Vị trí không hợp lệ.")

                case _:
                    print("Lựa chọn không hợp lệ")

        case 4:

            if len(playlist) == 0:

                print("\nDanh sách phát hiện đang trống!")
                continue

            print("\n----- SẮP XẾP / TRÍCH XUẤT -----")
            print("1. Sắp xếp A-Z")
            print("2. Nghe thử 3 bài đầu tiên")

            sort_choice = input("Nhập lựa chọn: ")

            if not sort_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue

            sort_choice = int(sort_choice)

            match sort_choice:

                case 1:

                    playlist.sort()

                    print("\nPlaylist sau khi sắp xếp:")

                    for index, song in enumerate(playlist, start=1):
                        print(f"{index}. {song}")

                case 2:

                    preview_list = playlist[:3]

                    print("\n3 bài hát đầu tiên:")

                    for index, song in enumerate(preview_list, start=1):
                        print(f"{index}. {song}")

                case _:
                    print("Lựa chọn không hợp lệ")

        case 5:

            print("\nCảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

        case _:

            print("Lựa chọn không hợp lệ")