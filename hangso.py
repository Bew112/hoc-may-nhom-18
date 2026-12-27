# -*- coding: utf-8 -*-
"""Tên cột, nhãn tiếng Việt, nhóm thuộc tính."""
CAC_COT = [
    "Marital status", "Application mode", "Application order", "Course",
    "Daytime/evening attendance", "Previous qualification",
    "Previous qualification (grade)", "Nacionality", "Mother's qualification",
    "Father's qualification", "Mother's occupation", "Father's occupation",
    "Admission grade", "Displaced", "Educational special needs", "Debtor",
    "Tuition fees up to date", "Gender", "Scholarship holder",
    "Age at enrollment", "International",
    "Curricular units 1st sem (credited)", "Curricular units 1st sem (enrolled)",
    "Curricular units 1st sem (evaluations)", "Curricular units 1st sem (approved)",
    "Curricular units 1st sem (grade)", "Curricular units 1st sem (without evaluations)",
    "Curricular units 2nd sem (credited)", "Curricular units 2nd sem (enrolled)",
    "Curricular units 2nd sem (evaluations)", "Curricular units 2nd sem (approved)",
    "Curricular units 2nd sem (grade)", "Curricular units 2nd sem (without evaluations)",
    "Unemployment rate", "Inflation rate", "GDP",
]
TEN_VI = {
    "Marital status": "Tình trạng hôn nhân", "Application mode": "Hình thức đăng ký xét tuyển",
    "Application order": "Thứ tự nguyện vọng", "Course": "Ngành học",
    "Daytime/evening attendance": "Học ban ngày/buổi tối",
    "Previous qualification": "Bằng cấp trước đó",
    "Previous qualification (grade)": "Điểm bằng cấp trước đó",
    "Nacionality": "Quốc tịch", "Mother's qualification": "Trình độ của mẹ",
    "Father's qualification": "Trình độ của cha", "Mother's occupation": "Nghề của mẹ",
    "Father's occupation": "Nghề của cha", "Admission grade": "Điểm đầu vào",
    "Displaced": "Sống xa nhà", "Educational special needs": "Nhu cầu giáo dục đặc biệt",
    "Debtor": "Đang nợ học phí", "Tuition fees up to date": "Đóng học phí đúng hạn",
    "Gender": "Giới tính (1 = nam, 0 = nữ)", "Scholarship holder": "Có học bổng",
    "Age at enrollment": "Tuổi khi nhập học", "International": "Sinh viên quốc tế",
    "Curricular units 1st sem (credited)": "HK1 – số môn được công nhận",
    "Curricular units 1st sem (enrolled)": "HK1 – số môn đăng ký",
    "Curricular units 1st sem (evaluations)": "HK1 – số lần đánh giá",
    "Curricular units 1st sem (approved)": "HK1 – số môn đã qua",
    "Curricular units 1st sem (grade)": "HK1 – điểm trung bình",
    "Curricular units 1st sem (without evaluations)": "HK1 – số môn chưa đánh giá",
    "Curricular units 2nd sem (credited)": "HK2 – số môn được công nhận",
    "Curricular units 2nd sem (enrolled)": "HK2 – số môn đăng ký",
    "Curricular units 2nd sem (evaluations)": "HK2 – số lần đánh giá",
    "Curricular units 2nd sem (approved)": "HK2 – số môn đã qua",
    "Curricular units 2nd sem (grade)": "HK2 – điểm trung bình",
    "Curricular units 2nd sem (without evaluations)": "HK2 – số môn chưa đánh giá",
    "Unemployment rate": "Tỷ lệ thất nghiệp", "Inflation rate": "Tỷ lệ lạm phát", "GDP": "GDP",
}
NHOM = {
    "Học lực": [c for c in CAC_COT if c.startswith("Curricular")],
    "Tài chính": ["Debtor", "Tuition fees up to date", "Scholarship holder"],
    "Đầu vào – ngành học": ["Application mode", "Application order", "Course",
                            "Daytime/evening attendance", "Previous qualification",
                            "Previous qualification (grade)", "Admission grade"],
    "Cá nhân – gia đình": ["Marital status", "Nacionality", "Mother's qualification",
                           "Father's qualification", "Mother's occupation",
                           "Father's occupation", "Displaced", "Educational special needs",
                           "Gender", "Age at enrollment", "International"],
    "Kinh tế vĩ mô": ["Unemployment rate", "Inflation rate", "GDP"],
}
NHAN_VI = {"Dropout": "Bỏ học", "Enrolled": "Đang học", "Graduate": "Tốt nghiệp"}
THU_TU_NHAN = ["Dropout", "Enrolled", "Graduate"]
MAU = {"Thấp": "#1F7A7A", "Trung bình": "#D9A400", "Cao": "#B8481A"}

