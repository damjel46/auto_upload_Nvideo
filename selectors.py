# naver_tv_uploader/selectors.py
"""Creator Studio 화면 로케이터. 실사이트 DOM이 다르면 이 파일만 수정하면 된다."""

# 채널 전환
# 2026-07: 실사이트 DevTools로 확인한 실제 값으로 수정 (#channel-btn은 추측이었고 실제로 존재하지 않았음)
CHANNEL_SWITCHER_BUTTON = '[class*="ButtonChannelWrap_channel_name"]'
# 2026-07: 실사이트 DevTools로 확인한 실제 값으로 수정 (.channel-item은 추측이었고 실제로 존재하지 않았음)
CHANNEL_ITEM = 'li[class*="ChannelDropdown_list_item"] button[class*="ChannelDropdown_button"]'

# 업로드 시작
CREATE_BUTTON_TEXT = "+ 만들기"
MENU_VIDEO_TEXT = "동영상 업로드"
MENU_CLIP_TEXT = "클립 업로드"

# 파일 선택
FILE_SELECT_BUTTON_TEXT = "파일 선택"

# 상세정보 입력
TITLE_INPUT = "#title-input"
DESC_INPUT = "#desc-input"
SAVE_BUTTON = "#save-btn"
ENCODING_STATUS = "#encoding-status"

# 커버 이미지(썸네일)
COVER_ICON_BUTTON = "#cover-icon-btn"
COVER_EMPTY_SLOT = "#cover-empty-slot"
COVER_1X1_EMPTY_SLOT = "#cover-1x1-empty-slot"
COVER_COMPLETE_BUTTON_TEXT = "완료"

# 로그인 상태 확인
LOGGED_IN_MARKER = CHANNEL_SWITCHER_BUTTON
