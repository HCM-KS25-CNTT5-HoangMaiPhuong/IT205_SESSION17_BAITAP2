current_playlist = []


def process_song_data():
    """
    Nhập và chuẩn hóa dữ liệu bài hát
    """

    song_title = input("Nhập tên bài hát: ").strip()
    artist_name = input("Nhập tên nghệ sĩ: ").strip()

    if song_title == "" or artist_name == "":
        print("Tên bài hát và Nghệ sĩ không được để trống.")
        return None

    genres_string = input(
        "Nhập danh sách thể loại, cách nhau bởi dấu phẩy: "
    )

    song_title = song_title.title()
    artist_name = artist_name.upper()

    genre_list = genres_string.split(",")

    for i in range(len(genre_list)):
        genre_list[i] = genre_list[i].strip()

    print("\nThông tin bài hát sau khi chuẩn hóa:")
    print("Tên bài hát:", song_title)
    print("Nghệ sĩ:", artist_name)
    print("Danh sách thể loại:", genre_list)
    print("Số lượng thể loại:", len(genre_list))

    return f"{song_title} - {artist_name}"


def show_playlist(playlist):
    """
    Hiển thị playlist
    """

    if len(playlist) == 0:
        print("Playlist hiện đang trống.")
        return

    print("\n--- PLAYLIST HIỆN TẠI ---")

    for index, song in enumerate(playlist, start=1):
        print(f"{index}. {song}")

    print("-------------------------")
    print(f"Tổng số bài hát hiện có: {len(playlist)}")




def add_song(playlist):

    print("\n--- THÊM BÀI HÁT MỚI ---")

    song = process_song_data()

    if song is None:
        return

    playlist.append(song)

    print(
        f"\nĐã thêm bài hát vào Playlist: {song}"
    )




def insert_song(playlist):

    print("\n--- CHÈN BÀI HÁT VÀO PLAYLIST ---")

    index_input = input(
        "Nhập vị trí index muốn chèn: "
    )

    if not index_input.isdigit():

        print("Vị trí chèn không hợp lệ.")
        print("Bài hát sẽ được thêm vào cuối Playlist.")

        insert_index = len(playlist)

    else:

        insert_index = int(index_input)

        if (
            insert_index < 0
            or
            insert_index > len(playlist)
        ):
            print("Vị trí chèn không hợp lệ.")
            print("Bài hát sẽ được thêm vào cuối Playlist.")

            insert_index = len(playlist)

    song = process_song_data()

    if song is None:
        return

    if insert_index == len(playlist):

        playlist.append(song)

        print(
            f"\nĐã thêm bài hát vào cuối Playlist: {song}"
        )

    else:

        playlist.insert(insert_index, song)

        print(
            f"\nĐã chèn bài hát vào vị trí index {insert_index}: {song}"
        )




def remove_song(playlist):

    print("\n--- XÓA BÀI HÁT THEO TÊN ---")

    song_name = input(
        "Nhập chính xác tên bài hát cần xóa: "
    )

    if song_name in playlist:

        playlist.remove(song_name)

        print(
            f"\nĐã xóa bài hát khỏi Playlist: {song_name}"
        )

    else:

        print(
            "\nBài hát không tồn tại trong Playlist."
        )




def pop_song(playlist):

    if len(playlist) == 0:

        print(
            "Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1)."
        )
        return

    removed_song = playlist.pop()

    print(
        f"\nĐã xóa bài hát cuối cùng: {removed_song}"
    )



def playlist_management(playlist):

    while True:

        print(
            "\n========== QUẢN LÝ DANH SÁCH PHÁT =========="
        )
        print("1. Chèn bài hát vào vị trí bất kỳ")
        print("2. Xóa bài hát theo tên chính xác")
        print("3. Xóa bài hát cuối cùng")
        print("4. Xem Playlist")
        print("5. Quay lại menu chính")
        print(
            "============================================"
        )

        choice = input(
            "Chọn chức năng con (1-5): "
        )

        if not choice.isdigit():
            print(
                "Lựa chọn phải là số nguyên, vui lòng nhập lại."
            )
            continue

        if choice == "1":
            insert_song(playlist)

        elif choice == "2":
            remove_song(playlist)

        elif choice == "3":
            pop_song(playlist)

        elif choice == "4":
            show_playlist(playlist)

        elif choice == "5":
            break

        else:
            print("Lựa chọn không hợp lệ.")

def search_and_replace(playlist):

    if len(playlist) == 0:

        print(
            "Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1)."
        )
        return

    print(
        "\n--- TÌM KIẾM VÀ THAY THẾ TÊN BÀI HÁT ---"
    )

    search_keyword = input(
        "Nhập từ khóa cần tìm: "
    )

    replace_keyword = input(
        "Nhập từ khóa thay thế: "
    )

    changed_count = 0

    print("\nCác bài hát đã được thay đổi:")

    for i in range(len(playlist)):

        song = playlist[i]

        if search_keyword.lower() in song.lower():

            old_song = song

            song_lower = song.lower()

            start_index = song_lower.find(
                search_keyword.lower()
            )

            end_index = (
                start_index +
                len(search_keyword)
            )

            new_song = (
                song[:start_index]
                +
                replace_keyword
                +
                song[end_index:]
            )

            playlist[i] = new_song

            changed_count += 1

            print(
                f"{changed_count}. {old_song} -> {new_song}"
            )

    if changed_count == 0:

        print(
            "Không tìm thấy bài hát nào chứa từ khóa này."
        )

    else:

        print(
            f"\nTổng số lần thay thế thành công: {changed_count}"
        )




def sort_playlist(playlist):

    if len(playlist) == 0:

        print(
            "Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1)."
        )
        return

    print(
        "\n--- SẮP XẾP DANH SÁCH PHÁT ---"
    )
    print("1. Sắp xếp A-Z")
    print("2. Đảo ngược danh sách")

    choice = input(
        "Chọn kiểu sắp xếp: "
    )

    if choice == "1":

        playlist.sort()

        print(
            "\nĐã sắp xếp Playlist theo thứ tự A-Z."
        )

    elif choice == "2":

        playlist.reverse()

        print(
            "\nĐã đảo ngược thứ tự Playlist."
        )

    else:

        print("Lựa chọn không hợp lệ.")
        return

    show_playlist(playlist)




def main():

    while True:

        print(
            "\n========== HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY =========="
        )
        print("1. Thêm bài hát mới & Phân tích dữ liệu")
        print("2. Quản lý danh sách phát")
        print("3. Tìm kiếm và thay thế tên bài hát")
        print("4. Sắp xếp danh sách phát")
        print("5. Thoát chương trình")
        print(
            "======================================================="
        )

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if not choice.isdigit():

            print(
                "Lựa chọn phải là số nguyên, vui lòng nhập lại."
            )
            continue

        if choice == "1":
            add_song(current_playlist)

        elif choice == "2":
            playlist_management(
                current_playlist
            )

        elif choice == "3":
            search_and_replace(
                current_playlist
            )

        elif choice == "4":
            sort_playlist(
                current_playlist
            )

        elif choice == "5":

            print(
                "\nDữ liệu Playlist đã được lưu. Đóng hệ thống Spotify Curation."
            )
            break

        else:

            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!"
            )


main()