"""
Khi người dùng gửi yêu cầu đến endpoint /getStudents, FastAPI sẽ gọi hàm get_students().
Hàm này lấy dữ liệu từ biến students nhưng lại nối danh sách với chuỗi bằng hàm str(), vì vậy kết quả trả về trở thành một chuỗi văn bản thay vì một mảng JSON.
FastAPI vẫn tự động chuyển chuỗi này sang JSON nhưng kiểu dữ liệu cuối cùng chỉ là một JSON string nên phía frontend không thể xử lý như một danh sách để duyệt và hiển thị từng phần tử.
Trong các REST API, dữ liệu nên được trả về dưới đúng kiểu dữ liệu gốc như list hoặc dictionary để FastAPI tự động chuyển đổi sang JSON.
khiến API không còn đúng mục đích trao đổi dữ liệu giữa backend và frontend, đồng thời gây khó khăn khi mở rộng hoặc bổ sung thêm các trường thông tin trong tương lai.
Tên endpoint /getStudents cũng chưa tuân theo quy ước RESTful vì sử dụng động từ get trong đường dẫn. Theo chuẩn REST, hành động đã được thể hiện bằng phương thức HTTP GET nên đường dẫn chỉ cần sử dụng danh từ biểu diễn tài nguyên. Do đó endpoint nên đổi thành /students để rõ ràng, ngắn gọn và đúng chuẩn thiết kế REST API.
"""

from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students
     