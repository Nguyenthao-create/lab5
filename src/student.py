"""Mô hình dữ liệu Sinh viên."""


class Student:
    """Lưu thông tin cơ bản của một sinh viên."""

    def __init__(self, student_id: str, full_name: str, major: str = ""):
        self.student_id = student_id.strip()
        self.full_name = full_name.strip()
        self.major = major.strip()

    def __str__(self) -> str:
        return (
            f"Ma SV: {self.student_id} | "
            f"Ho ten: {self.full_name} | "
            f"Nganh: {self.major or 'Chua cap nhat'}"
        )
