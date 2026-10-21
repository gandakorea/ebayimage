# eBay 이미지 API 경로 조사 — 2026-10-21

현재 작업은 문서 저장과 읽기 전용 조사다. 브라우저 수정, 사진 업로드·교체, 배포 및 신규 인증은 실행하지 않는다.

## 확인 근거

- `cloudflare-listing-work/src/worker.mjs`는 `/api/direct`와 `/api/automation/reference`를 executor로 연결한다. `/api/us-main-branding-20261021` 라우트는 없으며 나머지 미등록 `/api/` 요청에는 404를 반환한다.
- 앞선 동일 세션의 상태 전용 조회 기록 `implementation/live-verification/route-status.json`은 해당 경로의 HTTP 404와 동일한 기본 오류를 기록했다. 이번 조사에서는 인증 파일을 읽거나 운영 상태 요청을 새로 보내지 않았다. 따라서 현재 배포 전체 소스와 로컬 소스의 완전 일치까지 새로 검증한 것은 아니다.
- 프로젝트 `작업중/2026-10-21/us-main-no-footer/restore-verified.json`은 `sourceMatched:true`, `settingsPreserved:true`다. 임시 사진 수정 핸들러를 사용한 뒤 기존 소스로 복원한 기록이다. 임시 라우트 제거와 현재 라우터·404가 일치하며 키 오류라는 증거는 없다.

## 기존 경로의 용도와 한계

- 기존 Cloudflare `/api/direct`의 `upload`는 검증된 작업 패키지·시장·사진 순번·해시 및 기존 인증을 사용하여 eBay EPS로 전송하는 경로다. 사진 업로드 기능은 있으나 기존 판매 상품의 첫 사진만 교체하는 작업은 executor에서 발견되지 않았다. `publishUS`는 신규 AddFixedPriceItem이므로 사진 교체용으로 사용하면 안 된다. `reviseDescriptionUS`는 설명 전용이다.
- 이전 임시 `작업중/2026-10-21/us-main-no-footer/branding-api.mjs`는 정확한 미국 세 상품 ID·SKU·gandakorea/EBAY_US·Active 상태를 제한하고 `read/status/upload/apply`를 제공했다. 업로드는 eBay Media API `https://apim.ebay.com/commerce/media/v1_beta/image/create_image_from_file`, 수정은 Trading API `https://api.ebay.com/ws/api.dll`의 `ReviseFixedPriceItem`으로 PictureDetails만 보냈다. 나머지 사진은 기존 배열의 두 번째 이후를 유지한다.
- 이 임시 핸들러에는 이전 흰 배경 디자인의 SHA, 당시 사진 URL, 기존 실행 기록 접두어, `2026-10-22T00:00:00+09:00` 마감이 고정되어 있다. v3 파일에 그대로 실행할 수 없다.
- `tools/update_listing_images_20260913.ps1`는 과거 특정 품번용이며 미국 전체 사진 교체 후 호주 재고 사진도 수정한다. 현재 미국 첫 사진 3건만의 범위와 맞지 않으며 실행하지 않는다.
- `vercel-listing-work/app/api/automation/local-image/route.ts`는 구 Vercel의 바이너리 EPS 중계 기능이며 기존 상품 사진 교체 API가 아니다. 현재 운영 규칙은 구 Vercel 경로로 자동 복귀하지 않는다.

## 최소 복구 범위와 영향 (미실행)

기존 임시 핸들러 방식을 재사용하려면 현재 운영 Worker의 최신 원본·설정을 먼저 확인하고, 해당 라우트와 좁은 핸들러만 복구 배포해야 한다. 대상은 336854783197·336854803430·336854803774, 판매자는 gandakorea/EBAY_US로 고정한다. 승인된 v3 SHA와 최신 GetItem 사진 배열을 다시 고정하고 새 작업 기록 접두어 및 유효 실행 기간을 명시해야 한다. 기존 완료 기록을 삭제하거나 이전 실행을 재시도하지 않는다.

기존 서버 인증·바인딩·다른 라우트를 유지하고 새 인증이나 저장소는 만들지 않는다. 사진 바이너리는 EPS로만 전달하며 DB에는 기존 방식의 해시·URL·시도·결과 메타데이터만 기록한다. 업로드/수정 전 대상·사진 배열 비교와 중복 실행 방지, 수정 후 GetItem 전체 보존 항목·추가사진 URL/순서/개수 및 공개 이미지 검수가 필요하다. 배포는 같은 Worker를 바꾸므로 관련 없는 로컬 미커밋 코드를 통째로 배포하면 안 된다. 작업 종료 시 임시 경로 복원과 검증도 복구 범위에 포함한다.

이 문서는 복구 제안이며 코드 구현·운영 배포·사진 교체의 완료 기록이 아니다. 비밀값은 포함하지 않는다.
