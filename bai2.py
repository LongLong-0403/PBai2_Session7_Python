
"""
transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

transaction.strip()

parts = transaction.split("-")

student_name = parts[0].title()
course_code = parts[1]
amount = parts[2]
status = parts[3].upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount, "VND")
print("Trạng thái:", status)
"""
# (1) Phân tích lỗi
'''
Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
-> lý do là vì hàm strip() trong python cần được gán lại giá trị 


Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?
-> chuỗi giao dịch thực tế được phân tách bằng ký tự | 


Vì sao transaction.split("-") là sai?
-> vì trong chuỗi ban đầu đang được phân tách bằng ký tự | mà trong hàm split lại cắt bằng - nên sai 


Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch như thế nào?
    Tên học viên bị dính với mã khóa học
    Mã khóa học bị tách đôi
    Không còn đúng 4 phần dữ liệu
[
 '  nguyEN vAn a | PYTHON',
 '01 | 15000000 | paid  '
]


Vì sao cần .strip() lại từng phần sau khi split()?
    mỗi phần vẫn còn khoảng trắng.
    --> ví dụ : "  nguyEN vAn a " nên cần: strip() để làm sạch dữ liệu 

Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền?
-> Muốn format tiền bằng dấu phẩy: -> thì phải chuyển từ kiểu chuỗi sang kiểu dữ liệu số 
amount = int(amount)
sau đó -> sau đó mới format:f"{amount:,}"

'''
# dữ liệu giao dịch
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# xóa khoảng trắng đầu cuối
transaction = transaction.strip()

# tách dữ liệu theo dấu |
parts = transaction.split("|")

# chuẩn hóa từng phần dữ liệu
student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

# hiển thị báo cáo
print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", f"{amount:,} VND")
print("Trạng thái:", status)