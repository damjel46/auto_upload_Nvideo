# naver_tv_uploader/template_generator.py
"""제목/설명 글자수를 업로드유형에 맞게 사전 차단하는 엑셀 템플릿 생성."""
import openpyxl
from openpyxl.worksheet.datavalidation import DataValidation

from excel_io import HEADERS

LAST_ROW = 1000


def create_template(path: str) -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "업로드목록"
    ws.append(HEADERS)

    upload_type_dv = DataValidation(
        type="list", formula1='"동영상,클립"', allow_blank=False,
        errorTitle="업로드유형 오류", error="'동영상' 또는 '클립' 중 선택해주세요.",
    )
    ws.add_data_validation(upload_type_dv)
    upload_type_dv.add(f"B2:B{LAST_ROW}")

    title_dv = DataValidation(
        type="custom",
        formula1='=IF($B2="클립",LEN(D2)<=24,LEN(D2)<=120)',
        allow_blank=True,
        errorTitle="제목 글자수 초과",
        error="클립은 24자, 동영상은 120자 이하로 입력해주세요.",
    )
    ws.add_data_validation(title_dv)
    title_dv.add(f"D2:D{LAST_ROW}")

    desc_dv = DataValidation(
        type="custom",
        formula1='=IF($B2="클립",AND(LEN(E2)>=10,LEN(E2)<=200),LEN(E2)<=3000)',
        allow_blank=True,
        errorTitle="설명 글자수 오류",
        error="클립은 10~200자, 동영상은 3000자 이하로 입력해주세요.",
    )
    ws.add_data_validation(desc_dv)
    desc_dv.add(f"E2:E{LAST_ROW}")

    wb.save(path)
