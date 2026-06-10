# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def tinh_toan(data):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player_stats in data:
        name = player_stats[0]
        kills = player_stats[1]
        deaths = player_stats[2]
        assists = player_stats[3]

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)

            print(f'Tuyển thủ {name} có chỉ số KDA là: {kda}')

        except ZeroDivisionError:
            print(f'Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!')

        except ValueError:
            print(f'Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!')
    
    print('--- HOÀN TẤT ---')

# Chạy hệ thống
tinh_toan(data)