player_records = [
    ("Levi",    120, 2500),
    ("SofM",    150),
    ("Optimus", 100, "N/A")
]


def calculate_bonus(matches_played: int, mmr_score: float) -> float:
    """
    Tính thưởng RP theo công thức chuẩn:
    Bonus RP = (Số trận * 10) + (MMR * 0.5)
    Hàm chỉ chịu trách nhiệm tính toán (Single Responsibility).
    """
    return (matches_played * 10) + (mmr_score * 0.5)


def display_bonus_rankings(player_records: list):
    """
    Duyệt danh sách tuyển thủ, tính và hiển thị tiền thưởng RP.
    Xử lý các trường hợp dữ liệu bẩn để hệ thống không bị sập.
    """
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:
        print("Đang xử lý:", record)

        player_name = record[0]

        try:
            matches_played = record[1]
            mmr_str        = record[2]

            mmr_score = float(mmr_str)

            bonus_rp = calculate_bonus(matches_played, mmr_score)

            print(f"Tuyển thủ {player_name} nhận được {bonus_rp:.1f} RP")

        except IndexError:
            print(f"Tuyển thủ {player_name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            print(f"Tuyển thủ {player_name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


display_bonus_rankings(player_records)