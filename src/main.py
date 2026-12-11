"""Chương trình quản lý sinh viên chạy trên terminal."""

from student import Student


students = []


def add_student(student_list, student):
    """Thêm sinh viên nếu mã sinh viên chưa tồn tại."""
    if any(item.student_id.lower() == student.student_id.lower()
           for item in student_list):
        return False
    student_list.append(student)
    return True


def search_student(student_list, keyword):
    """Tìm sinh viên theo mã hoặc họ tên (không phân biệt hoa thường)."""
    keyword = keyword.strip().casefold()
    if not keyword:
        return []
    return [
        student for student in student_list
        if keyword in student.student_id.casefold()
        or keyword in student.full_name.casefold()
    ]


def show_students(student_list):
    """In danh sách sinh viên."""
    if not student_list:
        print("Danh sach sinh vien dang trong.")
        return
    print("\n--- DANH SACH SINH VIEN ---")
    for index, student in enumerate(student_list, start=1):
        print(f"{index}. {student}")


def main():
    while True:
        print("\n===== STUDENT MANAGER =====")
        print("1. Them sinh vien")
        print("2. Tim kiem sinh vien")
        print("3. Hien thi danh sach")
        print("0. Thoat")
        choice = input("Chon chuc nang: ").strip()

        if choice == "1":
            student_id = input("Ma sinh vien: ").strip()
            full_name = input("Ho va ten: ").strip()
            major = input("Nganh hoc: ").strip()
            if not student_id or not full_name:
                print("Ma sinh vien va ho ten khong duoc de trong.")
                continue
            student = Student(student_id, full_name, major)
            if add_student(students, student):
                print("Them sinh vien thanh cong.")
            else:
                print("Ma sinh vien da ton tai.")
        elif choice == "2":
            keyword = input("Nhap ma sinh vien hoac ten can tim: ")
            results = search_student(students, keyword)
            if results:
                show_students(results)
            else:
                print("Khong tim thay sinh vien phu hop.")
        elif choice == "3":
            show_students(students)
        elif choice == "0":
            print("Da thoat chuong trinh.")
            break
        else:
            print("Lua chon khong hop le. Vui long chon lai.")


if __name__ == "__main__":
    main()
