# naver_tv_uploader/selectors.py
"""Creator Studio 화면 로케이터. 실사이트 DOM이 다르면 이 파일만 수정하면 된다."""

# 채널 전환
# 2026-07: 실사이트 DevTools로 확인한 실제 값으로 수정 (#channel-btn은 추측이었고 실제로 존재하지 않았음)
CHANNEL_SWITCHER_BUTTON = '[class*="ButtonChannelWrap_channel_name"]'
# 2026-07: 실사이트 DevTools로 확인한 실제 값으로 수정 (.channel-item은 추측이었고 실제로 존재하지 않았음)
CHANNEL_ITEM = 'li[class*="ChannelDropdown_list_item"] button[class*="ChannelDropdown_button"]'

# 업로드 시작
# 2026-07: 실사이트 DevTools로 확인한 실제 값으로 수정 (버튼 접근성 이름은 "만들기"이며
# 앞의 "+"는 아이콘일 뿐 텍스트에 포함되지 않음)
CREATE_BUTTON_TEXT = "만들기"
MENU_VIDEO_TEXT = "동영상 업로드"
MENU_CLIP_TEXT = "클립 업로드"

# 파일 선택
FILE_SELECT_BUTTON_TEXT = "파일 선택"

# 상세정보 입력
# 2026-07: 실사이트에서 제목/설명 입력창의 실제 CSS 클래스(InputText_input_text__...)가
# 페이지의 다른 무관한 입력창(예: 택배코드)과 동일하게 재사용되어 CSS로는 구분이
# 안 됐다. 대신 접근성 라벨 텍스트로 찾는다 (upload_flow.py에서 get_by_role 사용).
TITLE_LABEL_TEXT = "제목"
DESC_LABEL_TEXT = "설명"
SAVE_BUTTON = 'button[class*="VideoDetailModal_button_save"]'
ENCODING_STATUS = "#encoding-status"  # 실사이트에서 아직 확인되지 않음 — upload_flow.py에서도 미사용

# 커버 이미지(썸네일)
COVER_ICON_BUTTON = 'button[class*="ThumbnailImageArea_button_cover_image"]'
# 2026-07: 실사이트 DevTools로 확인. 실사용 시 1:1 커버는 별도로 선택하지 않아도 되는
# 것으로 확인되어, 16:9 커버의 커스텀 업로드 칸만 클릭한다.
COVER_CUSTOM_UPLOAD_SLOT = 'button[class*="CoverImageModal_sample_thumbnail_wrap"]'
COVER_COMPLETE_BUTTON_TEXT = "완료"

# 공개 여부: 실사이트에서 새 업로드 시 기본값이 항상 "공개"는 아닐 수 있어, 저장 전에
# 명시적으로 "공개"를 선택한다. exact=True로 매칭해야 "비공개"/"공개 예약"과 헷갈리지 않는다.
PUBLIC_RADIO_LABEL_TEXT = "공개"

# 저장 후 인코딩 미완료 확인 팝업 (항상 뜨는 건 아님)
ENCODING_CONFIRM_BUTTON_TEXT = "확인"
ENCODING_CONFIRM_TIMEOUT_MS = 3000

# 로그인 상태 확인
LOGGED_IN_MARKER = CHANNEL_SWITCHER_BUTTON
