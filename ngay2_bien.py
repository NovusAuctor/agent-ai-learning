# Ngày 2 - Học về biến và kiểu dữ liệu
# Học viên: Đức Anh

print("=== Ngày 2: Biến và Kiểu dữ liệu ===\n")

# 1. Biến kiểu chuỗi (string)
ten = "Đức Anh"
mon_hoc = "Agent AI"

print("Tên tôi là:", ten)
print("Tôi đang học:", mon_hoc)

# 2. Biến kiểu số
tuoi = 23
nam_sinh = 2026 - tuoi

print(f"Tôi {tuoi} tuổi, sinh năm {nam_sinh}")

# 3. Sử dụng input() để lấy dữ liệu từ người dùng
print("\n--- Phần tương tác ---")
ten_nguoi_dung = input("Bạn tên là gì? ")
tuoi_nguoi_dung = int(input("Bạn bao nhiêu tuổi? "))   # chuyển sang số nguyên

print(f"Chào {ten_nguoi_dung}! Bạn {tuoi_nguoi_dung} tuổi.")

# 4. Tính toán đơn giản
nam_sinh_nguoi_dung = 2026 - tuoi_nguoi_dung
print(f"Vậy bạn sinh năm {nam_sinh_nguoi_dung}")

print("\n=== Ngày 2 hoàn thành! ===")
print("Hôm nay mình đã học cách sử dụng biến.")

# Bài tập Ngày 2
chieu_cao = float(input("Chiều cao của bạn là bao nhiêu (mét)? "))
can_nang = float(input("Cân nặng của bạn là bao nhiêu (kg)? "))

bmi = can_nang / (chieu_cao ** 2)
print(f"BMI của bạn là: {bmi:.2f}")