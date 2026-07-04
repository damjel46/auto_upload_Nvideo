# naver_tv_uploader/template_generator.py
"""제목/설명 글자수를 업로드유형에 맞게 사전 차단하는 엑셀 템플릿 생성."""
import openpyxl
from openpyxl.worksheet.datavalidation import DataValidation

from excel_io import HEADERS, TITLE_LIMITS, DESC_LIMITS

# Arbitrary generous ceiling for how many upload rows the template supports.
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

    clip_title_limit = TITLE_LIMITS["클립"]
    video_title_limit = TITLE_LIMITS["동영상"]
    # These formulas use a mixed reference ($B2: absolute column, relative row).
    # Excel re-relativizes the row per validated cell ONLY because the applied
    # range (D2:D{LAST_ROW} / E2:E{LAST_ROW}) starts at row 2, matching the
    # formula's own row 2. If the range's start row ever changes, the formula
    # string must be rewritten to match.
    title_dv = DataValidation(
        type="custom",
        formula1=(
            f'=IF($B2="클립",LEN(D2)<={clip_title_limit},'
            f'LEN(D2)<={video_title_limit})'
        ),
        allow_blank=True,
        errorTitle="제목 글자수 초과",
        error=(
            f'클립은 {clip_title_limit}자, 동영상은 {video_title_limit}자 '
            '이하로 입력해주세요.'
        ),
    )
    ws.add_data_validation(title_dv)
    title_dv.add(f"D2:D{LAST_ROW}")

    clip_desc_min, clip_desc_max = DESC_LIMITS["클립"]
    _, video_desc_max = DESC_LIMITS["동영상"]
    desc_dv = DataValidation(
        type="custom",
        formula1=(
            f'=IF($B2="클립",AND(LEN(E2)>={clip_desc_min},LEN(E2)<={clip_desc_max}),'
            f'LEN(E2)<={video_desc_max})'
        ),
        allow_blank=True,
        errorTitle="설명 글자수 오류",
        error=(
            f'클립은 {clip_desc_min}~{clip_desc_max}자, 동영상은 {video_desc_max}자 '
            '이하로 입력해주세요.'
        ),
    )
    ws.add_data_validation(desc_dv)
    desc_dv.add(f"E2:E{LAST_ROW}")

    wb.save(path)
