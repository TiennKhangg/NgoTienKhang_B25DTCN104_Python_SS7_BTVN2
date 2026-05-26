transaction = "nguyEN vAn a | PYTHON-01 | 15000000 | paid "
transaction.strip()
parts = transaction.split("|")
student_name = parts[0].title()
course_code = parts[1]
amount = parts[2]
status = parts[3].upper()
print(f"Học viên : {student_name}")
print(f"Khóa học : {course_code}")
print(f"Số tiền : {amount} VNĐ")
print(f"Trạng thái : {status}")

#transaction.strip() không làm thay đổi chuỗi ban đầu vì coder nhập sai ký tự "|" thành "-"
# chuỗi giao dịch thực tế được phân tách bởi ký tự "|"
# transaction.split("-") sai vì trong chuỗi là "|"
# sau khi tách  bằng delimiter sai các phần tử trong chuỗi sẽ bị gộp thành 1
# vì sau khi split() các phần tử có thể còn chứa khoảng trắng ở đầu và cuối
# cần chuyển amount từ chuỗi sang số trc khi định dạng tiền để dễ dàng cộng trừ nhân chia số tiền sau này
