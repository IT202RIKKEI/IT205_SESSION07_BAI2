transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

new_transaction = transaction.split("|")

student_name = new_transaction[0].strip().title()
course_id = new_transaction[1].strip().upper()
fee = f"{float(new_transaction[2].strip()):,.0f} VND"
status = new_transaction[3].upper().strip()


print("Học Viên: ", student_name)
print("Khóa học: ", course_id)
print("Số tiền: ", fee)
print("Trạng thái: ", status)