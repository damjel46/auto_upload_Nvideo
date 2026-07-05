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
# 2026-07: 실사이트 DevTools로 확인한 실제 값으로 수정 (#title-input/#desc-input/#save-btn은
# 추측이었고 실제로 존재하지 않았음). 제목/설명 입력창은 실사이트에서 바깥쪽이 감싸는
# div(role=generic, 포커스 불가)이고 실제 입력 가능한 요소는 그 안에 중첩되어 있어,
# :is(input, textarea, [contenteditable="true"])로 내부의 실제 입력 요소를 찾는다.
TITLE_INPUT = '[class*="InputText_input_text_area"] :is(input, textarea, [contenteditable="true"])'
DESC_INPUT = '[class*="InputTextArea_input_text_area"] :is(input, textarea, [contenteditable="true"])'
SAVE_BUTTON = 'button[class*="VideoDetailModal_button_save"]'
ENCODING_STATUS = "#encoding-status"  # 실사이트에서 아직 확인되지 않음 — upload_flow.py에서도 미사용

# 커버 이미지(썸네일)
COVER_ICON_BUTTON = 'button[class*="ThumbnailImageArea_button_cover_image"]'
COVER_EMPTY_SLOT = "#cover-empty-slot"  # 실사이트에서 아직 확인되지 않음
COVER_1X1_EMPTY_SLOT = "#cover-1x1-empty-slot"  # 실사이트에서 아직 확인되지 않음
COVER_COMPLETE_BUTTON_TEXT = "완료"

# 로그인 상태 확인
LOGGED_IN_MARKER = CHANNEL_SWITCHER_BUTTON
