from ortools.sat.python import cp_model


def main():
    # 1. Khởi tạo dữ liệu (Data for the example)
    num_nurses = 4
    num_shifts = 3  # 0: Sáng, 1: Chiều, 2: Đêm
    num_days = 3
    all_nurses = range(num_nurses)
    all_shifts = range(num_shifts)
    all_days = range(num_days)

    # 2. Tạo Model
    model = cp_model.CpModel()

    # 3. Tạo các biến quyết định (Decision variables)
    # shifts[(n, d, s)] = 1 nếu Y tá n làm việc vào ngày d, ca s. Ngược lại = 0.
    shifts = {}
    for n in all_nurses:
        for d in all_days:
            for s in all_shifts:
                shifts[(n, d, s)] = model.new_bool_var(f"shift_n{n}d{d}s{s}")

    # 4. Các ràng buộc (Constraints)

    # Ràng buộc a: Mỗi ca vào mỗi ngày phải có ĐÚNG 1 y tá trực
    for d in all_days:
        for s in all_shifts:
            model.add_exactly_one(shifts[(n, d, s)] for n in all_nurses)

    # Ràng buộc b: Mỗi y tá chỉ được làm TỐI ĐA 1 ca trong 1 ngày
    for n in all_nurses:
        for d in all_days:
            model.add_at_most_one(shifts[(n, d, s)] for s in all_shifts)

    # Ràng buộc c: Chia đều khối lượng công việc (Fair distribution)
    # Thử phân phối sao cho số ca mỗi người làm chênh lệch nhau ít nhất
    min_shifts_per_nurse = (num_shifts * num_days) // num_nurses
    if (num_shifts * num_days) % num_nurses == 0:
        max_shifts_per_nurse = min_shifts_per_nurse
    else:
        max_shifts_per_nurse = min_shifts_per_nurse + 1

    for n in all_nurses:
        num_shifts_worked = []
        for d in all_days:
            for s in all_shifts:
                num_shifts_worked.append(shifts[(n, d, s)])
        model.add(sum(num_shifts_worked) >= min_shifts_per_nurse)
        model.add(sum(num_shifts_worked) <= max_shifts_per_nurse)

    # 5. Khởi tạo Bộ giải bài toán (Solver)
    solver = cp_model.CpSolver()
    solver.parameters.linearization_level = 0

    # Enumerate all solutions (Tìm tất cả các phương án khả thi nếu muốn)
    # Ở đây chúng ta chỉ tìm và hiển thị một vài phương án đầu tiên

    class NursesPartialSolutionPrinter(cp_model.CpSolverSolutionCallback):
        """Printer hiển thị các kết quả tìm được."""

        def __init__(self, shifts, num_nurses, num_days, num_shifts, limit):
            cp_model.CpSolverSolutionCallback.__init__(self)
            self._shifts = shifts
            self._num_nurses = num_nurses
            self._num_days = num_days
            self._num_shifts = num_shifts
            self._solution_count = 0
            self._solution_limit = limit

        def on_solution_callback(self):
            self._solution_count += 1
            print(f"\n--- Phương án xếp lịch số {self._solution_count} ---")
            for d in range(self._num_days):
                print(f"Ngày {d}:")
                for n in range(self._num_nurses):
                    is_working = False
                    for s in range(self._num_shifts):
                        if self.value(self._shifts[(n, d, s)]):
                            is_working = True
                            print(f"  Y tá {n} làm Ca {s}")
                    if not is_working:
                        print(f"  Y tá {n} được NGHỈ")
            if self._solution_count >= self._solution_limit:
                print(f"\nDừng lại sau khi tìm thấy {self._solution_limit} giải pháp.")
                self.stop_search()

        def solution_count(self):
            return self._solution_count

    # Hiển thị tối đa 5 phương án xếp lịch khả thi để test thử
    solution_limit = 5
    solution_printer = NursesPartialSolutionPrinter(
        shifts, num_nurses, num_days, num_shifts, solution_limit
    )

    # 6. Tiến hành Giải 
    status = solver.search_all_solutions(model, solution_printer)

    # Kiểm tra trạng thái cuối cùng
    print()
    print(f"Trạng thái bộ giải: {solver.status_name(status)}")
    print(f"Tổng số giải pháp tìm thấy: {solution_printer.solution_count()}")


if __name__ == "__main__":
    main()