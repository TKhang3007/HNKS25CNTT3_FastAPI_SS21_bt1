import bcrypt

def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()

    has_password = bcrypt.hashpw(password.encode('utf-8'), salt)

    return has_password.decode('utf-8')

password = "Rikkei@123"

hashed_password = hash_password(password)
print(hashed_password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    check = bcrypt.checkpw(plain_password.encode(), hashed_password)

    return check

print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456", hashed_password))

# Không lưu password trực tiếp?
# Vì Database bị hack sẽ làm lộ mật khẩu

# Vì sao hash 2 lần khác nhau?
# Vì mỗi lần Bcrypt tạo Salt khác nhau

# Salt có tác dụng gì?
# Làm cho hash của cùng một mật khẩu khác nhau, giúp chống Rainbow Table