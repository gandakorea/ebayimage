# 도구 역할·검증·인계

프로젝트 루트 기준 상대 경로다. 환경을 옮기면 실제 파일·연결·의존성 존재부터 확인한다. 현재 규칙은 상위 `SKILL.md`가 기준이며 과거 기본 저장 경로·고정 배치·육안 검수 게이트를 자동 적용하지 않는다.

## 도구별 역할

- `tools/finalize_product_images.py`: Pillow 마무리. 캔버스·밝은 배경 정리·실제 라벨·고정 워터마크에 사용. 제품 자동 추출·판매자 문구 완전 제거 도구가 아니다.
- `assets/fonts/NotoSans-BoldItalic.ttf`: 승인 글꼴. 실제 로드 경로와 override 여부 확인.
- `tools/apply_us_main_branding.py`: 미국 메인 v3 로컬 고정 합성. 실제 seller/marketplace/photo-index를 명시한다. 네트워크·EPS·게시 기능이 아니다.
- `assets/branding/gandakorea/us-main-taegeuk-v3.png` 및 같은 이름 JSON: 승인 디자인·출처·해시·좌표. 옛 v1/v2/배지만 남기는 자산을 새 작업에 선택하지 않는다.
- `tools/restore_photo_pixels_20261004.py`: 특정 과거 두 품목 전용. 고정 GEN/FILES/ROI/라벨 좌표를 새 품번에 재사용하지 않는다.
- `cloudflare-listing-work/scripts/executor-client.mjs`: 승인된 등록 요청의 기존 Developer API 연결 경로. 작업 전 관련 운영·계정 문서 확인. 문서 정리 요청만으로 실행하지 않는다.
- `cloudflare-listing-work/scripts/verify-existing-eps.mjs`: 기존 성공 EPS 응답을 다시 조회하는 검증 경로. 업로드·게시 재시도 도구가 아니다.

현재 세션의 이미지 편집 도구는 실제 원본을 입력해 사용한다. Codex 연결이 Hermes에도 자동 제공된다고 가정하지 않는다. 실제 호출명·입력 파일·반환 파일을 남기고 인증값은 출력하지 않는다. 새로운 실행 스크립트가 필요하면 현재 환경의 도구 사용 지침을 먼저 따른다.

## 마무리 함정

- `ImageOps.fit`은 가장자리를 자를 수 있다. 먼저 제품·박스·라벨·케이블 전체가 들어가는 흰 정사각형 입력을 준비한다.
- `normalize_background`는 밝은 제품 표면도 바꿀 수 있다. 반사면·흰 플라스틱의 전후 픽셀과 외관을 비교한다.
- `--label-clear-height`의 흰 사각형이 제품을 지우지 않게 사진별 영역을 측정한다.
- `--content-scale`, `--content-offset-x/y`, `--label-source`, `--label-crop`, `--label-width`, `--label-top` 등은 새 원본마다 측정한다. 해상도가 다른 옛 좌표를 복사하지 않는다.
- 기본 워터마크 중심 y=500. 제품 미겹침·핀 보호로 옮겼으면 현재 최종 좌표와 사유를 기록한다. 예전 배치 override를 무조건 재사용하지 않는다.
- `make_watermark()`의 alpha bbox로 실제 폭264px과 합성 중심을 확인한다. 최종 PNG 제품 bbox를 워터마크 bbox로 오인하지 않는다. 정수 반올림0.5px과 수십px 오차는 다르다.
- 후보·마스크·확대 증거는 `작업중/`에 두고 검수 합격본만 현재 최종 루트로 저장한다.

## v3 고정 합성

실제 CLI 옵션은 실행 전 `--help`와 현재 구현을 확인한다. 기존 명령 형태:

```sh
python3 tools/apply_us_main_branding.py --source <워터마크까지_완성한_사진.png> --output <새_US-main-taegeuk-v3/품번.png> --seller gandakorea --marketplace EBAY_US --photo-index 0
```

자산은1000×250, 좌표(0,750). 실제 색 띠·배지 충돌 없이 흰 공간을 활용한다. 과거 “하단 전체 비우기” 검사가 최신 윤곽 배치와 충돌하면 구현·근거를 확인한다. 기존 출력을 덮어쓰거나 검증기를 끄지 않는다. 합성 영향 밖 픽셀과 고정 자산 일치를 기술적으로 확인하고 새 제작본은 직접 대조한다.

공유 `images`는 AU/US 추가사진용 흰 배경으로 유지하고 `usMainImage`에 미국 메인 경로·SHA만 연결한다. 미국 메인 사본을 추가사진으로 중복 업로드하지 않는다.

## EPS와 API 확인

전송 결과가 불명확하면 기존 성공 응답·run·해시를 먼저 확인한다. 정상 eBay HTTPS URL이라도 경로가 달라질 수 있으므로 URL 모양 하나만으로 실패를 단정하거나 허용 호스트 검증을 끄지 않는다. 기존 응답 검증 명령 형태:

```sh
node cloudflare-listing-work/scripts/verify-existing-eps.mjs 승인패키지.json 업로드응답.json 새검수결과.json
```

다운로드·픽셀 비교 같은 기술 검사는 외관 합격과 별개다. 신규 제작 시 원본과 실제 결과를 대조한다. **준비된 사진의 등록만 요청받은 경우 사진 육안 검수는 사용자 담당**이며 공개 갤러리/VIN 브라우저 검수를 강제하지 않는다. 실제 실행하지 않은 visual flags를 true로 쓰지 않는다.

## 인계 기록

품목별로 다음 정보를 연결한다.

1. 작업 범위·정확한 품번/접미사·엑셀 행·재고 통과 근거.
2. 원본 URL·파일·SHA256·각도·순번.
3. 실제 편집 도구·입력·반환 파일·오류/재편집 사유.
4. 실표기 복원 출처·ROI·변환·마스크와 원본 보존.
5. 최종 절대경로·SHA256·1000×1000 PNG·전체 장수·순서·US/AU 구분.
6. 워터마크 실제 bbox/중심·핀 보호 영역·장별 실제 검수자/결과.
7. 등록 승인 시 EPS URL/응답·해시 대응·게시 ID·계정·API 저장값·활성 상태.
8. 미완료·보류 사유·남은 단계. 사진 준비/EPS/게시/API 확인/육안 확인 각각의 실제 상태.

비밀키·토큰·비밀번호·인증값과 바이어 개인정보는 이 공개 가능 문서나 Git에 넣지 않는다. 사진 보관은 로컬, 전송은 eBay EPS다. Cloudflare/Vercel에는 작업표 문자 메타데이터·해시·URL·결과만 저장한다.
