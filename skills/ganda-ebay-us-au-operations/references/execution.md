# Developer API 실행·검증·복구

## 기존 경로부터 확인

- 실제 작업은 기존 eBay Developer 인증을 사용한다. Cloudflare/Vercel은 eBay 계정이나 이미지 보관소가 아니다. 현재 배포 소스·연결·권한과 로컬 실행기의 지원 동작을 먼저 확인한다.
- 프로젝트의 `cloudflare-listing-work/scripts/executor-client.mjs`, `src/executor.mjs`, `scripts/board-client.mjs`, `scripts/local-photo-validation.mjs`를 참조한다. 소스가 존재한다는 사실만으로 live에 같은 기능이 있다고 가정하지 않는다.
- 인증 정보는 기존 `.env.automation.local` 및 서버 secret 설정에서 사용하고 값은 출력하지 않는다. 키 이름 예시는 US/AU 각각의 CLIENT_ID, CLIENT_SECRET, REFRESH_TOKEN과 AUTOMATION_ADMIN_SECRET이다. 새 인증이나 토큰 복제를 기본 복구법으로 삼지 않는다.
- 임시 endpoint·D1 key·2시간 만료값·과거 사진 SHA를 다음 작업에 재사용하지 않는다. 과거 작업의 helper는 제거된 상태가 정상이다.

## 사진 전송과 신규 등록

1. 패키지에 정확한 행 UUID, 참고번호, 품번, 계정별 가격/정책/카테고리/호환표, 로컬 사진 경로·SHA·순서 및 별도 US 메인 경로를 연결한다.
2. 각 마켓의 토큰으로 실제 identity를 확인한다. 이미지도 해당 계정으로 EPS에 전송한다. 원본의 크기/형식/해시와 EPS 최대해상도 반환본을 대조한다. 현재 PNG 경로에서는 pixel MAE 0을 검증한다. JPEG/원본 보존 모드는 해당 검증 규격을 따르며 PNG 규격으로 위장하지 않는다.
3. 신규 등록은 실행기의 기존 begin/run → upload → 검증 → publish → API readback/qa 순서를 따른다. 지원 action과 승인 파일 스키마는 실제 코드를 읽는다. 상태가 불명확하면 같은 run의 receipt/status와 실제 게시 ID부터 확인한다.
4. 미국을 완료한 후 동일 품목 호주를 처리하고 정확한 작업표 행만 완료 저장한다. 게시 직후 item ID·seller·Active·가격/통화·수량·Seoul·정책·제목/설명·상세정보·호환표 전체·사진 장수/순서를 대조한다.

## 기존 상품 메인만 교체

- 변경 직전 GetItem 스냅샷을 확보하고 seller·item ID·SKU·품번·가격·현재 사진 URL을 정확히 한정한다. 필요한 이미지와 최종 SHA를 확정한다. 신규 등록을 하지 않는다.
- US Trading 상품은 `ReviseFixedPriceItem`의 PictureDetails로 승인된 사진 배열만 보낸다. 메인만 교체할 때 배열 `[새 EPS, ...기존 URL.slice(1)]`을 유지한다.
- AU가 Inventory API로 등록된 상품이면 Trading 수정이 거부될 수 있다. **기존 SKU**의 inventory item과 published offer를 먼저 GET하고 `product.imageUrls`만 교체한다. 다른 SKU/offer를 만들거나 재게시하지 않는다.
- AU Inventory PUT은 읽은 payload에서 읽기 전용 sku/locale·allocationByFormat 등을 해당 API 규격에 따라 제외하며, `Content-Language: en-AU`를 사용한다. 과거 오류의 `en_AU`를 그대로 재사용하지 않는다. 전후 inventory의 사진 외 필드 및 offer 전체가 동일한지 대조한다.
- 게시 후 GetItem으로 EPS asset 식별자·장수·순서를 확인하고 **추가사진 URL 완전 일치** 및 사진 외 보호 필드를 확인한다. ItemSpecifics 항목 순서·배송 제외국 순서의 단순 재정렬은 값 집합과 구분한다. 의미 변경을 정렬 문제로 무시하지 않는다.
- 보호 필드: ID/SKU/seller, Title, Description, 가격/통화, Quantity, 국가/도시, 카테고리/Storefront, ItemSpecifics, 전체 Compatibility/notes, SellerProfiles, ReturnPolicy, ShippingDetails, Condition, ListingType/Duration.
- 상품 자체를 잘못 등록해 대체하는 요청은 메인 교체와 구분한다. 기존 판매/주문 상태를 확인하고 사용자가 승인한 종료·정정 재등록 범위에서 수행하며 기존·새 US/AU ID를 연결한다. 판매가 있는 상품을 '판매 0 종료' 절차로 처리하지 않는다.

## QA 책임

- 준비된 사진의 등록만: 실제 API 증거를 확인하고 `inspectionMode: user`, `visualReviewDelegated: true`, `apiVerified: true` 등 실행기가 지원하는 책임 구분을 사용한다. 실제 보지 않은 publicGallery/VIN 검증을 true로 쓰지 않는다.
- 사진 제작·수정 포함: 에이전트가 최종 파일을 직접 검수하고 근거를 남긴다. EPS 픽셀 비교는 전송 검증이며 실제 사진 내용 검수의 대체물이 아니다.
- 요청한 한 필드 수정 중 다른 값이 바뀌었다면 정확히 비교·기록한다. 외부 동시 수정인지 불명확한 상태에서 이전 스냅샷으로 통째로 덮어쓰지 않는다.

## 오류·재시도

- 변경 요청 뒤 timeout/불명확 응답이면 새 run/신규 상품을 만들지 않는다. 서버 receipt/status, 실제 GetItem/offer 및 작업표를 조회해 이미 성공한 단계는 반복하지 않는다.
- 배포 직후 구버전 응답이 나온 경우 현재 live 코드와 정확한 대상의 서버 영수증을 확인한다. 404와 '전송은 성공했으나 응답 유실'을 구분해 미실행이 입증된 단계만 재시도한다.
- 일시 오류는 2026-11-11 규칙에 따라 5분 후 상태를 확인하고 실패 단계부터 재개한다. 대기는 60초 이하 단위로 나눠 사용자 입력/진행 보고를 확인한다. 일시 오류 재발 때 한 번 더 같은 간격으로 시도할 수 있으나 동일 실패를 무한 반복하지 않는다.
- 인증·2FA·권한·필수자료·플랫폼 제한은 실제 원인과 완료/미완료 단계를 기록한다. 제한을 우회하거나 필수 정보를 만들어 채우지 않는다. 해결 가능한 단계는 기존 승인 범위에서 계속한다.

## 작업표와 배포

- 작업표 읽기: `node cloudflare-listing-work/scripts/board-client.mjs read YYYY-MM-DD 새스냅샷.json`.
- 저장은 fresh snapshot의 원래 version으로 CAS 수행한다. 정확한 UUID의 메모·상태·품번·사진 장수 등 필요한 값만 수정한다. 빈 행·다른 상품·가격·타 작업자 메모를 보존하고 저장 후 다시 읽어 대조한다. 409 충돌은 새 버전을 강제로 대입하지 말고 변경 내용을 다시 검토한다.
- 요청 eBay 업무에 필요한 기존 실행기 수정·검증·배포는 2026-10-27 상시 승인 범위다. 무관한 서비스 변경·권한 확대·유료 업그레이드·파괴적 작업까지 확대하지 않는다.
- 배포 전 현재 live 모듈과 설정을 새로 보존한다. 로컬에 미배포 변경이 많으면 평소 deploy로 전체 소스를 덮지 않는다. 필요한 변경만 검증하고 binding/secret·assets·호환 설정을 보존한다.
- 임시 helper가 필요할 때는 admin 인증·정확한 seller/item/SKU·현재값·최종 이미지 SHA·기한·중복 실행 방지·영수증으로 범위를 한정한다. 이미지 본문은 eBay로 전달할 뿐 CF/Vercel/D1에 저장하지 않는다.
- API/코드 변경에 맞는 기존 테스트를 실행한다. 완료 후 임시 helper를 제거하고 **직전 최신 기준 코드**와 설정을 재조회한다. 그 사이 다른 변경이 생겼으면 오래된 baseline으로 복원하지 않는다. 최종 eBay readback도 보존한다.

## 완료 기록

로컬 작업 폴더에는 요청 범위, 전후 API, 원본/최종 파일 SHA, EPS QA, 게시/수정 영수증, 보호 필드 비교, US/AU 실제 ID, 작업표 전후 버전, 임시 코드 제거 근거와 completion.json을 남긴다. HANDOFF에는 마지막 성공 단계·실제 미완료·다음 안전한 단계만 요약한다. 저장소 문서에는 비밀값과 고객 원문을 포함하지 않는다.
