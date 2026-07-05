# naver_tv_uploader/build.ps1
# PyInstaller로 두 개의 배포용 exe를 생성한다.
# 사용법: 이 폴더(naver_tv_uploader)에서 `powershell -ExecutionPolicy Bypass -File build.ps1` 실행

Set-Location $PSScriptRoot

& ".venv\Scripts\python" -m pip install -r requirements-build.txt

& ".venv\Scripts\python" -m PyInstaller --onefile --collect-all playwright --name "네이버TV업로드" main.py
& ".venv\Scripts\python" -m PyInstaller --onefile --collect-all playwright --name "템플릿만들기" make_template.py

Write-Host ""
Write-Host "빌드 완료. dist\네이버TV업로드.exe / dist\템플릿만들기.exe 를 확인하세요."
