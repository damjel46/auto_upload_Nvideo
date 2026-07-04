# naver_tv_uploader/tests/test_template_generator.py
import openpyxl
import template_generator


def test_create_template_has_header_row(tmp_path):
    path = tmp_path / "template.xlsx"

    template_generator.create_template(str(path))

    wb = openpyxl.load_workbook(path)
    ws = wb.active
    header = [cell.value for cell in ws[1]]
    assert header == [
        "채널명", "업로드유형", "영상경로", "제목", "설명",
        "썸네일경로", "상태", "비고",
    ]


def test_create_template_has_three_data_validations(tmp_path):
    path = tmp_path / "template.xlsx"

    template_generator.create_template(str(path))

    wb = openpyxl.load_workbook(path)
    ws = wb.active
    assert len(ws.data_validations.dataValidation) == 3


def test_create_template_upload_type_validation_is_list(tmp_path):
    path = tmp_path / "template.xlsx"

    template_generator.create_template(str(path))

    wb = openpyxl.load_workbook(path)
    ws = wb.active
    list_validations = [
        dv for dv in ws.data_validations.dataValidation if dv.type == "list"
    ]
    assert len(list_validations) == 1
    assert "동영상" in list_validations[0].formula1
    assert "클립" in list_validations[0].formula1


def test_create_template_title_and_description_validations_have_expected_formulas(tmp_path):
    path = tmp_path / "template.xlsx"

    template_generator.create_template(str(path))

    wb = openpyxl.load_workbook(path)
    ws = wb.active
    custom_validations = {
        dv.sqref: dv.formula1
        for dv in ws.data_validations.dataValidation
        if dv.type == "custom"
    }
    title_formula = next(f for sqref, f in custom_validations.items() if "D2" in str(sqref))
    desc_formula = next(f for sqref, f in custom_validations.items() if "E2" in str(sqref))
    assert title_formula == '=IF($B2="클립",LEN(D2)<=24,LEN(D2)<=120)'
    assert desc_formula == '=IF($B2="클립",AND(LEN(E2)>=10,LEN(E2)<=200),LEN(E2)<=3000)'
