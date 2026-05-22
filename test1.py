record_password = 123456

count = 0
while count <= 3:
    input_password = int(input("Mời nhập mật khẩu của người dùng: "))
    if input_password == record_password:
        print("Đăng nhập thành công!")
        break
    else: 
        count += 1
        print("Mật khẩu sai! vui lòng nhập lại! Bạn còn ", (3 - count + 1), "lượt đăng nhập nữa!")

    
    