import os
import json
import csv

employees = []
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")
CSV_FILE = os.path.join(BASE_DIR, "data.csv")


def loadFromJson() -> bool:
    """
    Đọc dữ liệu nhân viên từ file JSON.

    Returns:
        True nếu đọc thành công, False nếu file không tồn tại hoặc lỗi
    """
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as file:
            employeeList = json.load(file)
            print(f"Đã tải {len(employeeList)} sinh viên từ {DATA_FILE}")
            for employee in employeeList:
                employees.append(employee)
            return True
    except FileNotFoundError:
        return False
    except json.JSONDecodeError:
        print("Lỗi đọc file JSON.")
        return False


loadFromJson()


# Hàm lấy danh sách sinh viên
def getAllEmployees(employeeList=None):
    if employeeList is None:
        employeeList = employees

    if not employeeList:
        print("Danh sách trống!")
        return

    print("============ DANH SÁCH NHÂN VIÊN =============")
    print(
        f"{'ID':<6} | {'Name':<15} | {'Basic salary':<20} | "
        f"{'Work day':<8} | {'Efficiency':<10} | {'Real salary':<20} | "
        f"{'Rating':<10}"
    )
    for employee in employeeList:
        print(
            f"{employee["id"]:<6} | "
            f"{employee["name"]:<15} | "
            f"{employee["basic_salary"]:<20.2f} | "
            f"{employee["work_day"]:<8} | "
            f"{employee["efficiency"]:<10} | "
            f"{employee["real_salary"]:<20.2f} | "
            f"{employee["rating"]:<10}"
        )


# Hàm check trùng lặp mã nhân viên
def existEmployeeById(id: str) -> bool:
    for employee in employees:
        if employee["id"] == id:
            return True
    return False


# Hàm kiểm tra số ngày công
def validateWordkDay(workDay: int) -> bool:
    if workDay > 31:
        return True
    return False


# Hàm kiểm tra xếp loại
def ratingEmployee(efficiency: float) -> str:
    if efficiency >= 1.2:
        return "Xuất sắc"
    elif efficiency >= 1.0:
        return "Tốt"
    else:
        return "Trung bình"


# Hàm thêm 1 nhân viên
def addEmployee():
    nums = int(input("Nhập vào số nhân viên cần thêm:"))

    for i in range(nums):
        print(f"Nhập vào thông tin nhân viên thứ {i+1}:")
        while True:
            try:
                id = input("Nhập mã nhân viên: ")
            except ValueError:
                print("Mã nhân viên không hợp lệ. Vui lòng nhập lại.")
                continue

            if (existEmployeeById(id)):
                print("Mã nhân viên đã tồn tại. Vui lòng nhập lại.")
                continue
            else:
                break

        name = input("Nhập tên: ")
        basic_salary = float(input("Nhập lương cơ bản: "))     

        while True:
            try:
                work_day = int(input("Nhập số ngày công: "))
            except ValueError:
                print("Ngày công phải 1 số hợp lệ!")     

            if (validateWordkDay(work_day)):
                print("Ngày công phải nhỏ hơn 31!. Vui lòng nhập lại!")
                continue
            else:
                break

        efficiency = float(input("Nhập vào hiệu suất: "))
        real_salary = basic_salary * (work_day / 26) * efficiency
        rating = ratingEmployee(efficiency)

        newEmployee = {
            "id": id,
            "name": name,
            "basic_salary": basic_salary,
            "work_day": work_day,
            "efficiency": efficiency,
            "real_salary": real_salary,
            "rating": rating
        }

        employees.append(newEmployee)
        print("Thêm nhân viên thành công!")
        

# Hàm lấy ra thông tin nhân viên
def getEmployeeById(id: str):
    for employee in employees:
        if employee["id"] == id:
            return employee
    return None


# Hàm cập nhật nhân viên
def updateEmployee():
    employeeId = input("Nhập vào id nhân viên cần cập nhật: ")
    employee = getEmployeeById(employeeId)

    if (employee is None):
        print(f"Không tìm thấy nhân viên có id là {employeeId}!")
        return
    
    while True:
        print("\n--- Menu cập nhật nhân viên ---")
        print("1. Cập nhật tên")
        print("2. Cập nhật lương cơ bản")
        print("3. Cập nhật ngày công")
        print("4. Cập nhật hiệu suất")
        print("5. Thoát cập nhật")

        try:
            choice = int(input("Lựa chọn của bạn: "))
        except ValueError:
            print("Vui lòng nhập vào 1 số hợp lệ!")
            continue

        match choice:
            case 1: employee["name"] = input("Nhập tên mới: ")
            case 2: 
                employee["basic_salary"] = float(input("Nhập lương cơ bản: "))
            case 3: employee["work_day"] = int(input("Nhập số ngày công: "))
            case 4: employee["efficiency"] = float(input("Nhập hiệu suất: "))
            case 5: 
                print("Thoát menu cập nhật!")
                break
            case _: print("Vui lòng chọn lại từ 1 - 5!")

        result = (employee["work_day"] / 26) * employee["efficiency"]
        employee["real_salary"] = employee["basic_salary"] * result

        employee["rating"] = ratingEmployee(employee["efficiency"])
        print("Cập nhật thành công!")


# Hàm xóa 1 nhân viên theo id
def deleteEmployee():
    employeeId = input("Nhập vào id nhân viên cần xóa: ")
    employee = getEmployeeById(employeeId)

    if (employee is None):
        print(f"Không tìm thấy nhân viên có id là {employeeId}!")
        return
    
    print(f"Bạn có chắc chắn xóa nhân viên có id là {employeeId} không?")
    confirm = input("Nhập xác nhận (y/n): ")

    if confirm == "y":
        employees.remove(employee)
        print(f"Xóa nhân viên có id là {employeeId} thành công!")
    elif confirm == "n":
        print("Hủy xác nhận xóa!")


def searchEmployeeByKeyWord(keyword: str, field: str = "name"):
    keyword = keyword.lower().strip()
    result = []

    for employee in employees:
        value = employee.get(field, "").lower()
        if keyword in value:
            result.append(employee)
    return result


# Hàm tìm kiếm nhân viên
def searchEmployee():
    while True:
        print("\n--- Menu tìm kiếm nhân viên ---")
        print("1. Tìm kiếm nhân viên theo id")
        print("2. Tìm kiếm nhân viên theo tên")
        print("3. Thoát tìm kiếm")

        try:
            choice = int(input("Lựa chọn của bạn: "))
        except ValueError:
            print("Vui lòng nhập vào 1 số hợp lệ!")
            continue

        match choice:
            case 1:
                id = input("Nhập vào id nhân viên cần tìm: ")
                employee_found_by_id = searchEmployeeByKeyWord(id, "id")
                getAllEmployees(employee_found_by_id)
            case 2:
                name = input("Nhập vào tên cần tìm: ")
                employee_found_by_name = searchEmployeeByKeyWord(name, "name")
                getAllEmployees(employee_found_by_name)
            case 3:
                print("Thoát menu tìm kiếm!")
                break
            case _: print("Vui lòng chọn lại từ 1 - 3!")


# Hàm sắp xếp nhân viên
def sortEmployee():
    while True:
        print("\n--- Menu sắp xếp nhân viên ---")
        print("1. Sắp xếp nhân viên theo lương thực giảm dần")
        print("2. Sắp xếp nhân viên theo tên tăng dần")
        print("3. Thoát menu sắp xếp")

        try:
            choice = int(input("Lựa chọn của bạn: "))
        except ValueError:
            print("Vui lòng nhập vào 1 số hợp lệ!")
            continue

        match choice:
            case 1: 
                employees.sort(key=lambda x: x["real_salary"], reverse=True)
                print("Đã sắp xếp theo lương thực giảm dần!")
            case 2:
                employees.sort(key=lambda x: x["name"])
                print("Đã sắp xếp theo tên tăng dần!")
            case 3:
                print("Thoát menu sắp xếp!")
                break
            case _: print("Vui lòng chọn lại từ 1 - 3!")

        getAllEmployees()


# Hàm thống kê số lượng nhân viên
def statisticEmployees():
    if (len(employees) == 0):
        print("Danh sách trống!")
        return

    stats = {"Xuất sắc": 0, "Tốt": 0, "Yếu": 0}
    for employee in employees:
        stats[employee["rating"]] += 1

    print(f"\nTổng số nhân viên: {len(employees)}")
    print(f"Xuất sắc: {stats['Xuất sắc']} nhân viên")
    print(f"Tốt: {stats['Tốt']} nhân viên")
    print(f"Yếu: {stats['Yếu']} nhân viên")


# Hàm lưu dữ liệu vào json
def saveToJson():
    """
    Lưu dữ liệu nhân viên vào file JSON.
    """
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(employees, file, ensure_ascii=False, indent=2)
        print(f"Đã lưu dữ liệu vào {DATA_FILE}")
    except Exception as e:
        print(f"Lỗi khi lưu dữ liệu: {e}")


# Hàm lưu dữ liệu vào file csv
def saveToCsv():
    """
    Lưu dữ liệu nhân viên vào file CSV.
    """
    try:
        if len(employees) == 0:
            print("Không có dữ liệu để lưu.")
            return

        with open(CSV_FILE, 'w', encoding='utf-8', newline='') as file:
            fieldnames = ['id', 'name', 'basic_salary', 'work_day',
                          'efficiency', 'real_salary',
                          'rating']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(employees)
        print(f"Đã lưu dữ liệu vào {CSV_FILE}")
    except Exception as e:
        print(f"Lỗi khi lưu CSV: {e}")


# Hàm xuất dữ liệu sinh viên ra file csv
def exportToCsv():
    """
    Xuất toàn bộ danh sách nhân viên ra file CSV.
    """
    print("\n--- LƯU VÀO FILE CSV ---")
    saveToCsv()


while True:
    print("==========================MENU=======================")
    print("1. Hiển thị danh sách nhân viên")
    print("2. Thêm mới nhân viên")
    print("3. Cập nhật thông tin nhân viên")
    print("4. Xóa nhân viên")
    print("5. Tìm kiếm nhân viên")
    print("6. Sắp xếp danh sách nhân viên")
    print("7. Thống kê nhân sự")
    print("8. Vẽ biểu đồ thống kê")
    print("9. Lưu vào file csv")
    print("10. Thoát")

    try:
        choice = int(input("Lựa chọn của bạn: "))
    except ValueError:
        print("Vui lòng nhập vào 1 số hợp lệ!")
        continue

    match choice:
        case 1: getAllEmployees()
        case 2: addEmployee()
        case 3: updateEmployee()
        case 4: deleteEmployee()
        case 5: searchEmployee()
        case 6: sortEmployee()
        case 7: statisticEmployees()
        case 8: continue
        case 9: exportToCsv()
        case 10: 
            print("Đã thoát chương trình. Hẹn gặp lại!")
            saveToJson()
            break
        case _: print("Vui lòng chọn lại từ 1 - 10!")