# naver_tv_uploader/build.ps1
# PyInstaller로 두 개의 배포용 exe를 생성한다.
# 사용법: 이 폴더(naver_tv_uploader)에서 `powershell -ExecutionPolicy Bypass -File build.ps1` 실행

$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

function Assert-LastExitCodeZero($stepName) {
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[$stepName] 실패 (종료 코드 $LASTEXITCODE). 빌드를 중단합니다." -ForegroundColor Red
        exit 1
    }
}

& ".venv\Scripts\python" -m pip install -r requirements-build.txt
Assert-LastExitCodeZero "pip install"

& ".venv\Scripts\python" -m PyInstaller --onefile --collect-all playwright --name "네이버TV업로드" main.py
Assert-LastExitCodeZero "네이버TV업로드.exe 빌드"

& ".venv\Scripts\python" -m PyInstaller --onefile --name "템플릿만들기" make_template.py
Assert-LastExitCodeZero "템플릿만들기.exe 빌드"

Write-Host ""
Write-Host "빌드 완료. dist\네이버TV업로드.exe / dist\템플릿만들기.exe 를 확인하세요."
Write-Host ""
Write-Host "주의:" -ForegroundColor Yellow
Write-Host "- 이 exe들은 코드 서명이 안 되어 있어, Windows 스마트 앱 컨트롤(Smart App Control)이나"
Write-Host "  SmartScreen이 실행을 막을 수 있습니다. 배포 전에 대상 PC에서 직접 실행해보고,"
Write-Host "  차단되면 '추가 정보 > 실행' 또는 관리자 승인/예외 등록이 필요할 수 있습니다."
Write-Host "- 네이버TV업로드.exe는 대상 PC에 크롬(Chrome)이 설치되어 있어야 동작합니다."
