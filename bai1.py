# (1) PHÂN TÍCH LỖI (Code Review)
# Lỗi ZeroDivisionError: Do tuyển thủ ShowMaker có Deaths = "0". Khi ép kiểu và chia cho 0 (/ int(d)), Python báo lỗi toán học không hợp lệ và làm sập chương trình.
# Lỗi khi xử lý Chovy: Sẽ gặp lỗi ValueError. Vì số Deaths của Chovy là chữ "ba", Python không thể ép kiểu chuỗi chữ thành số nguyên bằng hàm int().
# Đánh giá Clean Code: Cách đặt tên biến hiện tại quá vắn tắt (ds, x, n, k, d, a), không có ý nghĩa. Nên đổi thành tên tường minh: player_list, player, name, kills, deaths, assists để code tự giải thích (Self-documenting).
# Lợi ích tách hàm (DRY): Giúp tái sử dụng công thức ở nhiều nơi khác và dễ bảo trì (nếu ban tổ chức đổi công thức tính KDA, chỉ cần sửa tại một chỗ duy nhất trong hàm đó).

# Dữ liệu chuẩn hóa đầu vào
players_data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills: str, deaths: str, assists: str) -> float:
    """Hàm chuyên trách tính toán KDA"""
    int_k = int(kills)
    int_d = int(deaths)
    int_a = int(assists)
    
    if int_d == 0:
        raise ZeroDivisionError
    return (int_k + int_a) / int_d

def process_tournament_kda(player_list: list):
    """Hàm duyệt danh sách và in kết quả kèm bẫy lỗi"""
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player in player_list:
        name, kills, deaths, assists = player # Unpack rõ ràng
        
        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.1f}")
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            
    print("--- HOÀN TẤT ---")

# Chạy chương trình
process_tournament_kda(players_data)