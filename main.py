from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()
students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class StudentSchema(BaseModel):
    code: str = Field(..., min_length=2)
    name: str = Field(..., min_length=2)
    email: str = Field(..., min_length=2)
    age: int = Field(..., gt=0)

# LẤY TẤT CẢ SINH VIÊN
@app.get("/students")
def get_std():
    if len(students) == 0:
        raise HTTPException (
            status_code=404,
            detail= "Hiện danh sách chưa có sinh viên."
        )
    return {
        "message": "Lấy danh sách sinh viên thành công!",
        "data": students
    }

# LẤY SINH VIÊN THEO ID
@app.get("/students/{std_id}")
def get_std_by_id(std_id: int):
    if len(students) == 0:
        raise HTTPException (
            status_code=404,
            detail= "Hiện danh sách chưa có sinh viên."
        )
    curr_std = [std for std in students if std_id == std.get('id')]
    if not curr_std:
        raise HTTPException(
            status_code=404,
            detail="ID không tồn tại!"
        )
    return {
        "message": f"Lấy sinh viên có ID {std_id} thành công!",
        "data": curr_std
    }

# LẤY SINH VIÊN THEO THUỘC TÍNH
@app.get("/student")
def get_std_by_attribute(
    key_word: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None
):
    filtered_std = students
    if len(filtered_std) == 0:
        raise HTTPException (
            status_code=404,
            detail= "Hiện danh sách chưa có sinh viên."
        )
    if key_word:
        filtered_std = [std for std in students if key_word.lower() in std.get('name').lower() or key_word.upper() in std.get('code') or key_word.lower() in std.get('email').lower()]
    
    if min_age is not None:
        filtered_std = [std for std in students if std.get('age') >= min_age]
    
    if max_age is not None:
        filtered_std = [std for std in students if std.get('age') <= max_age]

    if not filtered_std:
        raise HTTPException (
            status_code=404,
            detail= "Không tìm thấy sinh viên nào phù hợp với bộ chọn lọc!"
        )
    return {
        "message": "Lấy thành công sinh viên phù hợp với bộ lọc",
        "data": filtered_std
    }

# THÊM SINH VIÊN
@app.post("/students/post")
def add_std(student: StudentSchema):
    list_code = [std.get('code') for std in students]
    new_std = {
        "id": len(students) + 1,
        "code": student.code.upper(),
        "name": student.name.title(),
        "email": student.email,
        "age": student.age
    }
    if new_std.get('code') in list_code:
        raise HTTPException (
            status_code=409,
            detail="Mã code đã tồn tại!"
        )
    students.append(new_std)
    return {
        "message": "Thêm sinh viên thành công!",
        "data": new_std
    }

# CẬP NHẬT SINH VIÊN
@app.put("/student/{std_id}")
def update_std(std_id: int, std_update: StudentSchema):
    if len(students) == 0:
        raise HTTPException (
            status_code=404,
            detail= "Hiện danh sách chưa có sinh viên."
        )
    curr_std = next((std for std in students if std.get('id') == std_id), None)
    if not curr_std:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên!"
        )
    curr_std.update(std_update.model_dump())
    return {
        "message": "Cập nhật sinh viên thành công!",
        "data": curr_std
    }

# XÓA SINH VIÊN
@app.delete("/student/{std_id}")
def delete_std(std_id: int):
    if len(students) == 0:
        raise HTTPException (
            status_code=404,
            detail= "Hiện danh sách chưa có sinh viên."
        )
    curr_std = next((std for std in students if std.get('id') == std_id), None)
    if not curr_std:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên!"
        )
    students.remove(curr_std)
    return {
        "message": "Xóa sinh viên thành công!",
        "data": students
    }