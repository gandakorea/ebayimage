# 기존 도구와 검증

아래 경로는 현재 프로젝트 `/Users/gandakorea/Documents/ebay` 기준이다. 이식 시 실제 프로젝트 위치를 확인하며 파일이나 연결이 존재한다고 가정하지 않는다. 이 스킬 ZIP은 도구·글꼴·사진을 포함하지 않는다.

- `tools/finalize_product_images.py`: Pillow 기반 마무리. 1000px 변환, 배경 밝은 영역 정리, 원본 라벨 배치, 승인 워터마크를 처리한다. 제품 추출·판매자 문구 완전 제거 도구가 아니다.
- `assets/fonts/NotoSans-BoldItalic.ttf`: 승인 글꼴. 다른 폰트나 환경 변수 override로 바뀌지 않았는지 실제 로드 경로를 확인한다.
- `tools/restore_photo_pixels_20261004.py`: **25110-2G500·81320-F2040 전용 과거 작업 기록**. GEN/FILES/PUMP_RECTS/DOOR_LABELS/DOOR_OVERLAYS와 복원 ROI 등이 고정되어 있다. 범용 도구로 새 품번에 실행하지 않는다.
- `cloudflare-listing-work/scripts/executor-client.mjs`: 등록 요청이 있는 경우 기존 승인 패키지와 최종 경로·해시로 EPS에 전달하는 경로. 사용 전 `docs/CLOUDFLARE_OPERATION.md`, `docs/EBAY_ACCOUNTS.md`, `docs/LISTING_RULES.md`를 읽는다.
- `cloudflare-listing-work/scripts/verify-existing-eps.mjs`: 저장된 성공 EPS 응답을 재조회해 검수한다. 업로드 재시도 도구가 아니다. 결과 불확실이면 기존 응답·상태부터 확인한다.

## finalize 전에 확인

`ImageOps.fit`은 정사각형 변환 중 가장자리를 자를 수 있다. 먼저 모든 제품·박스·라벨·케이블이 들어가는 흰 정사각형 입력을 만든다. `normalize_background`는 밝은 제품 표면에도 영향을 줄 수 있으므로 최종 픽셀을 눈으로 비교한다. `--label-clear-height`의 흰 사각형이 실물까지 지우지 않도록 장별 영역을 확인한다.

대표 옵션은 `--output-dir`, `--part-number`, `--start-index`, `--content-scale`, `--content-offset-x/y`, `--label-source`, `--label-crop`, `--label-width`, `--label-top`이다. 현재 장의 좌표를 새로 측정하고 입력별 옵션 수·순서를 맞춘다. `--watermark-center-y`는 현재 기준 **500**이어야 하며 과거 배치의 override를 복사하지 않는다. 후보 출력은 `작업중/`에 두고 직접 검수 후 바탕화면으로 옮긴다.

## 실합성 워터마크 확인

`make_watermark()`는 알파 경계로 잘라 폭264px로 리사이즈한다. 호출 인자만 보지 말고 최종 합성 위치와 워터마크 레이어의 실제 alpha bbox를 기록한다. bbox의 좌우·상하 중앙이 캔버스 (500,500)에 맞는지 확인한다. 정수 픽셀 반올림에 따른 최대0.5px 차이와 수십px의 좌표 override 오류를 구분한다. PNG 전체의 제품 bbox를 워터마크 bbox로 오인하지 않는다. 실합성 뒤에도 중요 표기와 충돌 여부를 직접 확인한다.

## 장별 인계 항목

원본 파일·SHA256 / 품번·각도·순번 / 편집 도구와 실제 입력·반환 파일 / 복원 원본·ROI·변환 / 최종 절대경로·SHA256 / 1000px 전장·확대 검수 / 실제 워터마크 bbox / EPS 응답·검수 / 공개 갤러리·API 장수·순서와 검수자 출처를 연결한다. 기술 검사 통과와 외관 합격은 별도 판정이다.
