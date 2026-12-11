# HƯỚNG DẪN THỰC HÀNH GIT FLOW & CODE REVIEW

> Thực hiện trong terminal tại thư mục gốc của dự án. Thay URL bằng URL repository GitHub của bạn nếu khác.

## A. Khởi tạo và đẩy mã nguồn
```bash
git init
git add .
git commit -m "Initial commit: Student Manager"
git branch -M main
git remote add origin https://github.com/<TEN_TAI_KHOAN>/<TEN_REPOSITORY>.git
git push -u origin main
```
Nếu `origin` đã tồn tại, dùng `git remote set-url origin <URL_REPOSITORY>` thay vì thêm remote lần nữa.

## B. Tạo nhánh develop
```bash
git switch -c develop
git push -u origin develop
```

## C. Tách tính năng thành các nhánh
Để mỗi Pull Request có thay đổi riêng, nên tạo nhánh từ `develop` trước khi thực hiện phần việc tương ứng.

Ví dụ khi làm tính năng thêm sinh viên:
```bash
git switch develop
git switch -c feature/add-student
# Chỉnh sửa phần thêm sinh viên
git add .
git commit -m "Add student creation feature"
git push -u origin feature/add-student
```
Trên GitHub: mở Pull requests → New pull request → chọn base `develop`, compare `feature/add-student` → Create pull request.

Ví dụ tính năng tìm kiếm:
```bash
git switch develop
git switch -c feature/search-student
# Chỉnh sửa phần tìm kiếm
git add .
git commit -m "Add student search feature"
git push -u origin feature/search-student
```
Tạo Pull Request thứ hai với base `develop` và compare `feature/search-student`.

## D. Code Review
- Mở Pull Request.
- Kiểm tra tên hàm, cách xử lý dữ liệu rỗng, mã sinh viên trùng và kết quả tìm kiếm.
- Để lại nhận xét cụ thể tại dòng code cần sửa.
- Chỉ chọn Approve/Merge sau khi đã kiểm tra và sửa lỗi.
- Chụp ảnh màn hình Pull Request và phần review thực tế.

## E. Thực hành xung đột README
Để tạo conflict thật, cần có hai nhánh cùng sửa một dòng trong `README.md`:
```bash
git switch develop
git switch -c feature/readme-a
# Sửa một dòng trong README.md, ví dụ mô tả dự án
git add README.md
git commit -m "Update README from branch A"

git switch develop
git switch -c feature/readme-b
# Sửa chính dòng đó theo nội dung khác
git add README.md
git commit -m "Update README from branch B"

git switch feature/readme-a
git merge feature/readme-b
```
Nếu Git báo conflict, mở `README.md`, chọn nội dung cuối cùng phù hợp và xóa các dấu đánh dấu:
`<<<<<<<`, `=======`, `>>>>>>>`.

Sau đó:
```bash
git add README.md
git commit -m "Resolve README merge conflict"
```

## F. Kiểm tra và lưu minh chứng
```bash
git status
git branch -a
git log --oneline --graph --decorate --all
python src/main.py
```
Chụp ảnh kết quả thật và lưu vào thư mục `screenshots/` theo danh sách trong README.md.

**Lưu ý quan trọng:** Không tạo ảnh giả hoặc ghi rằng đã tạo PR/review/merge nếu chưa thực hiện trên GitHub.
