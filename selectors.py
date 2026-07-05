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
# 2026-07: 실사이트 DevTools로 확인. 16:9/1:1 커버 모두 같은 컴포넌트(클래스)를 재사용하며,
# 각 섹션의 "커스텀 업로드" 칸은 문서 순서상 첫 번째로 나온다 (16:9가 위, 1:1이 아래).
# thumbnail.py에서 .nth(0)/.nth(1)로 구분한다. 1:1 섹션은 아직 실사이트에서 직접
# 확인되지 않았으므로, 두 섹션 모두 이 클래스를 재사용한다는 가정은 검증이 더 필요하다.
COVER_CUSTOM_UPLOAD_SLOT = 'button[class*="CoverImageModal_sample_thumbnail_wrap"]'
COVER_COMPLETE_BUTTON_TEXT = "완료"

# 로그인 상태 확인
LOGGED_IN_MARKER = CHANNEL_SWITCHER_BUTTON
