from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, id, name, salary_day, work_days, allowance):
        self.id = id
        self.name = name
        self.salary_day = salary_day
        self.work_days = work_days
        self.allowance = allowance
        self.total_income = 0
        self.income_type = ""

        self.calculate_income()
        self.classify_income()
    
    def calculate_income(self):
        self.total_income = self.salary_day * self.work_days + self.allowance
        return self.total_income

    def classify_income(self):
        if self.total_income < 9000000:
            self.income_type = "Thấp"
        elif self.total_income < 15000000:
            self.income_type = "Trung bình"
        elif self.total_income < 30000000:
            self.income_type = "Khá"
        else:
            self.income_type = "Cao"

class EmployeeManager:
    def __init__(self):
        self.employees = [
            Employee("NV001", "Nguyễn Văn A", 200000, 22, 1000000), 
            Employee("NV002", "Trần Thị B", 400000, 25, 1500000),
            Employee("NV003", "Lê Văn C", 600000, 26, 2000000),
            Employee("NV004", "Phạm Thị D", 800000, 24, 3000000),
            Employee("NV005", "Hoàng Văn E", 1200000, 25, 5000000)
        ]

    def show_all(self):
        if not self.employees:
            print('Danh sách hiện tại không có nhân viên nào')
            return 
        print('--- DANH SÁCH NHÂN VIÊN ---')
        print(f'{"Mã NV":<7} | {"Họ tên":<20} | {"Lương ngày":<15} | {"Số ngày công":<15} | {"Phụ cấp":<15} | {"Tổng thu nhập":<15} | {"Loại thu nhập":<15}')
        print('-'*120)
        for item in self.employees:
            total_income = f'{item.total_income:,}'
            salary_day = f'{item.salary_day:,}'
            allowance = f'{item.allowance:,}'
            print(f'{item.id:<7} | {item.name:<20} | {salary_day:<15} | {item.work_days:<15} | {allowance:<15} | {total_income:<15} | {item.income_type:<15}')

    def add_employee(self):
        print('--- THÊM NHÂN VIÊN MỚI ---')
        input_id = input('Nhập vào mã nhân viên: ').strip().upper()
        if input_id == "":
            print('Mã nhân viên không được để trống!')
            return
        
        for item in self.employees:
            if input_id == item.id:
                print('[Lỗi]: Mã nhân viên đã tồn tại!')
                return

        input_name = input('Nhập vào họ tên nhân viên: ').strip().title()
        if input_name == "":
            print('[Lỗi]: Họ tên không được để trống!')
            return

        try:
            input_salary_day = int(input('Nhập vào lương/ngày của nhân viên: '))
            if input_salary_day < 0:
                print('[Lỗi]: Lương của nhân viên không thể là số âm!')
                return
            input_allowance = int(input('Nhập vào phụ cấp của nhân viên: '))
            if input_allowance < 0:
                print('[Lỗi]: Phụ cấp của nhân viên không thể là số âm!')
                return
            input_work_days = int(input('Nhập vào số ngày công của nhân viên: '))
            if input_work_days < 0 or input_work_days > 31:
                print('[Lỗi]: Số ngày công của nhân viên không hợp lệ!')
                return      
        except ValueError:
            print('[Lỗi]: Dữ liệu nhập vào không hợp lệ!')
            return

        new_employee = Employee(
            id=input_id, 
            name=input_name,
            salary_day=input_salary_day,
            allowance=input_allowance, 
            work_days=input_work_days
        )
        self.employees.append(new_employee)
        print(f'[Thành Công]: Đã thêm thành công nhân viên {input_name}')

    def update_employee(self):
        print('--- CẬP NHẬT THÔNG TIN NHÂN VIÊN ---')
        input_id = input('Nhập vào mã nhân viên cần update: ').strip().upper()
        if input_id == "":
            print('Mã nhân viên không được để trống!')
            return
        
        for item in self.employees:
            if input_id == item.id:
                try:
                    input_salary_day = int(input('Nhập vào lương/ngày mới của nhân viên: '))
                    if input_salary_day < 0:
                        print('[Lỗi]: Lương của nhân viên không thể là số âm!')
                        return
                    input_allowance = int(input('Nhập vào phụ cấp mới của nhân viên: '))
                    if input_allowance < 0:
                        print('[Lỗi]: Phụ cấp của nhân viên không thể là số âm!')
                        return
                    input_work_days = int(input('Nhập vào số ngày công mới của nhân viên: '))
                    if input_work_days < 0 or input_work_days > 31:
                        print('[Lỗi]: Số ngày công của nhân viên không hợp lệ!')
                        return      
                except ValueError:
                    print('[Lỗi]: Dữ liệu nhập vào không hợp lệ!')
                    return

                item.salary_day = input_salary_day
                item.allowance = input_allowance
                item.work_days = input_work_days
                # Cập nhật lại thu nhập và phân loại sau khi sửa dữ liệu
                item.calculate_income()
                item.classify_income()
                print(f'[Thành Công]: Đã cập nhật thông tin nhân viên {item.name}')
                return

        print(f'[Lỗi]: Không tìm thấy nhân viên có mã {input_id}')

    def delete_employee(self):
        print('--- XÓA NHÂN VIÊN ---')
        input_id = input('Nhập vào mã nhân viên cần xóa: ').strip().upper()
        if input_id == "":
            print('Mã nhân viên không được để trống!')
            return

        for item in self.employees:
            if item.id == input_id:
                confirm = input(f'Bạn có chắc chắn muốn xóa nhân viên {item.name} không? (Y/N): ').strip().upper()
                if confirm == 'Y':
                    self.employees.remove(item)
                    print('[Thành Công]: Đã xóa nhân viên.')
                else:
                    print('Hủy bỏ thao tác xóa.')
                return
        print(f'[Lỗi]: Không tìm thấy nhân viên có mã {input_id}')

    def search_employee(self):
        print('--- TÌM KIẾM NHÂN VIÊN ---')
        keyword = input('Nhập mã hoặc tên nhân viên cần tìm: ').strip().lower()
        if keyword == "":
            print('Từ khóa tìm kiếm không được để trống!')
            return

        results = []
        for item in self.employees:
            if keyword in item.id.lower() or keyword in item.name.lower():
                results.append(item)

        if not results:
            print('Không tìm thấy nhân viên nào khớp với từ khóa.')
        else:
            print(f'Tìm thấy {len(results)} nhân viên phù hợp:')
            print(f'{"Mã NV":<7} | {"Họ tên":<20} | {"Lương ngày":<15} | {"Số ngày công":<15} | {"Phụ cấp":<15} | {"Tổng thu nhập":<15} | {"Loại thu nhập":<15}')
            print('-'*120)
            for item in results:
                total_income = f'{item.total_income:,}'
                salary_day = f'{item.salary_day:,}'
                allowance = f'{item.allowance:,}'
                print(f'{item.id:<7} | {item.name:<20} | {salary_day:<15} | {item.work_days:<15} | {allowance:<15} | {total_income:<15} | {item.income_type:<15}')

    def statistics(self):
        print('--- THỐNG KÊ NHÂN VIÊN ---')
        if not self.employees:
            print('Không có dữ liệu để thống kê.')
            return

        total_emp = len(self.employees)
        stats = {"Thấp": 0, "Trung bình": 0, "Khá": 0, "Cao": 0}
        total_payroll = 0

        for item in self.employees:
            stats[item.income_type] += 1
            total_payroll += item.total_income

        print(f'Tổng số lượng nhân viên: {total_emp}')
        print(f'Tổng ngân sách chi trả lương: {total_payroll:,} VND')
        print('Tỷ lệ phân loại thu nhập:')
        for rank, count in stats.items():
            percentage = (count / total_emp) * 100
            print(f' - Loại {rank:<10}: {count} nhân viên ({percentage:.1f}%)')

def main():
    manager = EmployeeManager()
    option = ''
    while option != '7':
        print('\n================ MENU ================')
        print('1. Hiển thị danh sách nhân viên')
        print('2. Thêm nhân viên mới')
        print('3. Cập nhật nhân viên')
        print('4. Xóa nhân viên')
        print('5. Tìm kiếm nhân viên')
        print('6. Thống kê dữ liệu')
        print('7. Thoát')
        print('=====================================')

        option = input('Nhập lựa chọn của bạn(1-7): ').strip()

        match option:
            case '1':
                print()
                manager.show_all()
            case '2':
                print()
                manager.add_employee()
            case '3':
                print()
                manager.update_employee()
            case '4':
                print()
                manager.delete_employee()
            case '5':
                print()
                manager.search_employee()
            case '6':
                print()
                manager.statistics()
            case '7':
                print('\nThoát chương trình. Tạm biệt!')
            case _:
                print('Lựa chọn của bạn không hợp lệ!')

if __name__ == "__main__":
    main()