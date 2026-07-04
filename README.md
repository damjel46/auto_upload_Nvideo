# 네이버TV 업로드 자동화

## 설치
Python 3.10 이상이 필요하다 (`str | None` 타입 힌트 문법 사용). 먼저 터미널에서 `python --version`을 입력해 파이썬이 설치되어 있고 PATH에 잡혀 있는지 확인한다. 명령을 인식하지 못한다면 python.org에서 Python 3.10 이상을 설치해야 하며, 설치 화면에서 "Add Python to PATH" 체크박스를 반드시 선택한다.

```bash
cd naver_tv_uploader
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m playwright install chromium
```

`venv`는 이 프로젝트 전용 파이썬 환경을 만드는 단계이고, `playwright install chromium`은 Playwright가 실제로 제어할 브라우저(Chromium)를 별도로 내려받는 단계라 위처럼 따로 실행해야 한다.

## 엑셀 템플릿 만들기
```bash
.venv\Scripts\python -c "import template_generator; template_generator.create_template('업로드목록.xlsx')"
```
생성된 파일의 컬럼 순서는 채널명 / 업로드유형 / 영상경로 / 제목 / 설명 / 썸네일경로 / 상태 / 비고 이다. 이 중 앞 6개 컬럼을 채워 넣는다.

- 업로드유형은 드롭다운(동영상/클립)이며, 제목·설명은 업로드유형에 맞는 글자수(동영상 제목 120자, 클립 제목 24자, 동영상 설명 0~3000자, 클립 설명 10~200자)를 벗어나면 입력 시 엑셀이 막아준다.
- 상태/비고 컬럼은 직접 입력하지 않는다. 업로드 자동화 실행이 끝날 때마다 도구가 각 행의 처리 결과(`완료` 또는 실패 사유)를 같은 엑셀 파일에 자동으로 기록한다.

## 실행
```bash
.venv\Scripts\python main.py 업로드목록.xlsx
```

최초 실행 시 브라우저 창이 뜨고, 로그인이 안 되어 있으면 안내 메시지가 뜬다. 브라우저에서 네이버 로그인을 마친 뒤 터미널에서 Enter를 누르면 로그인 여부를 확인하고 이어서 진행된다. 로그인이 아직 확인되지 않으면 다시 안내 메시지가 뜨며, 최대 5회까지 재시도할 수 있다(5회 모두 실패하면 오류를 내고 종료한다). 이후 실행부터는 `chrome_profile` 폴더에 로그인 세션이 저장되어 있어 다시 로그인할 필요가 없다.

실행이 끝나면 처리 건수 요약(`완료 N건, 실패 N건`)과 상세 로그 파일(`upload_log_YYYYMMDD_HHMMSS.txt`) 경로가 출력된다. 이 로그 파일은 명령을 실행한 터미널의 현재 폴더가 아니라, 항상 `main.py`가 있는 `naver_tv_uploader` 폴더 바로 안에 생성된다. 같은 엑셀 파일에도 행별 상태/비고가 기록되므로, 실패한 행만 수정한 뒤 **같은 파일로 다시 실행하면 이미 `완료`로 표시된 행은 건너뛰고 나머지만 처리한다.** 재실행은 안전하다.

### 옵션
- `--profile-dir <경로>`: 로그인 세션을 저장할 Chrome 프로필 폴더 (기본값: `chrome_profile`)
- `--headless`: 브라우저 창을 띄우지 않고 실행한다. **이미 로그인이 완료된 프로필이 있어야 하며**, 로그인이 안 되어 있으면 터미널에서 Enter로 로그인할 방법이 없어 오류로 종료된다. 기본값은 headless가 아닌, 창이 보이는 모드다.

### 로그인이 꼬였을 때
로그인이 갑자기 안 되거나, 화면이 멈춘 것처럼 보이거나, 다른 네이버 계정으로 바꾸고 싶다면 `chrome_profile` 폴더를 삭제(또는 `--profile-dir`로 다른 폴더 지정)하고 다시 실행하면 된다. 로그인 정보가 없는 새 프로필로 취급되어 처음처럼 로그인 절차를 다시 안내해 준다.

### 오류 처리
파일이 없거나(`FileNotFoundError`), 엑셀 헤더가 올바르지 않거나(`ValueError`), 로그인을 끝내 확인할 수 없는 경우(`RuntimeError`) 등 알려진 문제는 파이썬 traceback 대신 `오류: <메시지>` 형식으로 출력하고 종료 코드 1로 깔끔하게 종료한다. 이런 메시지가 보이면 프로그램이 깨진 것이 아니라 입력값이나 로그인 상태를 확인해야 한다는 뜻이다.

## 실사이트 첫 실행 시 확인할 것
`selectors.py`의 값들은 스크린샷에서 추정한 것이라, 실제 사이트 DOM과 다를 수 있다. 첫 실행은 반드시 `--headless` 옵션 없이 헤드리스가 아닌 상태로 실행해 브라우저 동작을 직접 보면서, 클릭이 실패하는 지점이 있으면 `selectors.py`의 해당 상수를 실제 요소에 맞게 수정한다.

## 테스트
```bash
.venv\Scripts\python -m pytest tests/ -v
```
브라우저 계층 테스트는 실제 네이버 사이트가 아니라 `tests/fixtures/studio.html` 모형 화면을 대상으로 한다.
