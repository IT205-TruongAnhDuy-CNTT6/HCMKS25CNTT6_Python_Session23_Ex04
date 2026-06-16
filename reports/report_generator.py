from datetime import datetime
from colorama import Fore, init
from utils.score_utils import calculate_average
init(autoreset=True)

def display_student_scores(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("\n--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        average_score = calculate_average(student["scores"])
        if average_score >= 8:
            rank = "Giỏi"
        elif average_score >= 6.5:
            rank = "Khá"
        elif average_score >= 5:
            rank = "Trung bình"
        else:
            rank = "Yếu"
        print(
            f"{index}. [{student['student_id']}] "
            f"{student['name']} | "
            f"Điểm: {student['scores']} | "
            f"ĐTB: {average_score:.2f} - {rank}"
        )

def export_learning_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    total_students = len(records)
    passed_students = 0
    failed_students = 0
    for student in records:
        average_score = calculate_average(student["scores"])
        if average_score >= 5:
            passed_students += 1
        else:
            failed_students += 1
    report_time = datetime.now()
    with open(
        "learning_report.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write("BÁO CÁO HỌC TẬP\n")
        file.write(f"Thời gian tạo: {report_time}\n")
        file.write(f"Tổng số sinh viên: {total_students}\n")
        file.write(
            f"Số sinh viên đạt yêu cầu: {passed_students}\n"
        )
        file.write(
            f"Số sinh viên cần cải thiện: {failed_students}\n"
        )
    print("\n--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed_students}")
    print(f"Số sinh viên cần cải thiện: {failed_students}")
    print(
        Fore.GREEN
        + ">> Đã xuất báo cáo ra file learning_report.txt"
    )