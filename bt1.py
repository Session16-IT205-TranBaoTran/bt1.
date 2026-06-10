# I. Phân tích lỗi (Analysis)
# 1. Tại sao raw_diagnosis.strip() và raw_diagnosis.title() không thay đổi giá trị gốc?
# Trong Python, kiểu dữ liệu chuỗi (String) có tính chất bất biến (Immutable). Điều này có nghĩa là một đối tượng chuỗi sau khi được tạo ra sẽ không thể bị sửa đổi cấu trúc dữ liệu bên trong.

# Các phương thức như .strip() hay .title() khi được gọi sẽ không thao tác trực tiếp trên chuỗi gốc mà chúng tiến hành xử lý và trả về một đối tượng chuỗi hoàn toàn mới vùng nhớ khác. Do lập trình viên trước đó chỉ gọi hàm mà không gán kết quả trả về vào bất kỳ biến nào, chuỗi mới bị hủy ngay lập tức và biến raw_diagnosis vẫn giữ nguyên giá trị lỗi ban đầu.

# 2. Cú pháp gán biến để lưu lại giá trị chuỗi mới
# Để ghi đè và lưu giữ giá trị đã qua xử lý của các hàm chuỗi, ta cần sử dụng toán tử gán (=) để cập nhật lại giá trị cho biến:

# Python
# raw_diagnosis = raw_diagnosis.strip().title()
# 3. Cách hoạt động của phương thức extend() với tham số là String
# Hàm extend() của đối tượng List trong Python có nhiệm vụ nhận vào một Iterable (một tập hợp có thể lặp qua được như List, Tuple, String) và thêm từng phần tử của tập hợp đó vào cuối danh sách hiện tại.

# Khi ta truyền một chuỗi (String) vào extend(), Python sẽ coi chuỗi đó là một tập hợp của các ký tự đơn lẻ. Do đó, thay vì thêm cả cụm từ, nó sẽ duyệt qua từng ký tự một (bao gồm cả chữ cái và khoảng trắng) rồi ném rời rạc chúng vào danh sách, dẫn đến hiện tượng dữ liệu bị "vỡ vụn" như [' ', 'v', 'i', 'E', 'm', ...].

# 4. Phương thức thay thế để đưa nguyên vẹn một chuỗi vào List
# Để thêm toàn bộ một đối tượng (trong trường hợp này là nguyên cả cụm chuỗi chẩn đoán bệnh) vào cuối danh sách mà không bị phân tách, chúng ta phải sử dụng phương thức append().

# II. Mã nguồn sửa đổi (Source Code)
# Python
# patient_diagnoses = ["Sốt Xuất Huyết"]

# def add_diagnosis(raw_diagnosis, current_list):
#     normalized_diagnosis = raw_diagnosis.strip().title()
#     current_list.append(normalized_diagnosis)
#     return current_list

# new_diagnosis = "  viEm phE QUan  "

# updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
# print("Hồ sơ bệnh án (Các chẩn đoán):", upd















