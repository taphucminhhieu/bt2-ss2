# from fastapi import FastAPI

# app = FastAPI()
# students = [
#     {"id": 1, "name": "An"},
#     {"id": 2, "name": "Binh"},
#     {"id": 3, "name": "Cuong"},
# ]


# @app.get("/students")
# def get_students():
#     return students[0]

# phân tích lỗi
#  endpoint hiện tại là student
#  vì endpoint là student không phải students theo yêu cậu
#   ds sinh viên mà lại có nhiều sinh viên nên danh từ số nhiều
#   yêu cầu là in ds ra thì có thể là in toàn bộ ds nên chỉ cần chả về return là đc
#   dạng GET /students

# sửaa theo yêu cầu
from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]


@app.get("/GET/students")
def get_GET_students():
    return students
