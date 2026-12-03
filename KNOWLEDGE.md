# Ganda Korea 작업 지식과 스킬

2026-12-04 정리. 저장소: https://github.com/gandakorea/ebayimage

사진 작업의 노하우·방법·확정 규칙과 프로젝트 주요 운영 기준을 다음 문서에서 확인한다. 날짜별 지시를 반복 덧붙이는 대신 현재 실행 기준과 과거 원문을 구분했다. 최신 사용자 지시와 `AGENTS.md`가 우선한다.

## 사진 작업 스킬

[skills/ebay-product-photos/SKILL.md](skills/ebay-product-photos/SKILL.md)가 진입점이다. YAML name/description을 갖춘 Codex 스킬이며 이 폴더 전체를 유지한다. 현재 `~/.codex/skills/ebay-product-photos`가 이 폴더를 가리키는 심볼릭 링크임을 확인했으므로 이번 수정은 현재 Codex 스킬에도 적용된다. 다른 컴퓨터에서는 링크·설치 상태를 별도로 확인한다.

- [보유점 확인과 저장](skills/ebay-product-photos/references/inventory-and-storage.md): 지정108개 목록, 현재 재고10곳,60초 간격, 세션 만료 복구, 보류 상태·파일, 최신 저장 폴더.
- [편집 노하우와 실패 복구](skills/ebay-product-photos/references/photo-techniques.md): 원본 검증, 판매자 문구 제거, 실제 라벨/홀로그램/각인 복원, 유형별 배치, 워터마크·핀 보호, 원본 대조, 실제 실패 사례.
- [도구와 검증](skills/ebay-product-photos/references/tools-and-verification.md): 공통 마무리·v3 고정 합성·EPS 재검증, 크롭/색상/마스크 함정, 사진별 인계 기록.
- [통합 전 원문 보존본](skills/ebay-product-photos/references/rule-history-before-20261204.md): 감사·과거 작업 확인용. 현재 실행 지침으로 사용하지 않는다.

사진 편집 요청과 준비된 사진의 등록 요청은 다르다. 신규 제작본은 장별 원본 대조를 수행하고, 등록만 하는 요청의 사진 육안 검수는 사용자 담당으로 기록한다.

## 그 밖의 주요 운영 내용

[docs/PROJECT_OPERATING_RULES.md](docs/PROJECT_OPERATING_RULES.md)에 서비스별 브라우저, US/AU 계정 분리, 품목별 실행 순서, 배송정책,13% 자동광고 유지, 제목/상세정보/호환, 바이어 답장 승인, 메일·메모, 로컬/EPS 보관, 배포·권한·기록 원칙을 정리했다.

## 원래의 상세 자료

| 자료 | 용도 |
| --- | --- |
| [AGENTS.md](AGENTS.md) | 날짜별 사용자 확정 지시와 프로젝트 작업 기준 |
| [작업규칙.md](작업규칙.md) | 원본 보존·라벨·배치의 상세 시각 규격 |
| [PHOTO_EDITING_PLAYBOOK](docs/PHOTO_EDITING_PLAYBOOK.md) | 실제 편집 실패·복원·도구 연결 사례 |
| [PHOTO_SCRIPT_RULES](docs/PHOTO_SCRIPT_RULES.md) | 스크립트 역할·원본 복원·검증 함정 |
| [US_MAIN_TAEGEUK_V3](docs/US_MAIN_TAEGEUK_V3.md) | 미국 메인 승인 자산과 합성 배경 |
| [EBAY_ACCOUNTS](docs/EBAY_ACCOUNTS.md) | 계정 분리 |
| [LISTING_RULES](docs/LISTING_RULES.md) | 제목·설명·상세정보·호환의 상세 규칙 |
| [CLOUDFLARE_OPERATION](docs/CLOUDFLARE_OPERATION.md) | 작업표·실행기 운영 |
| [WORKFLOW](docs/WORKFLOW.md) | 작업·결과 기록 흐름 |

기존 문서에는 예전 SSD/happy 경로·최대4장·5% 광고·US 전체 후 AU·띠 중단·고정 사각 배치 등 대체된 규칙이 남아 있다. 각 주제의 최신 지시를 적용한다. 과거 실행 ID·성공 결과는 당시 근거이며 현재 실행 완료의 증거가 아니다.

원본 사진·작업중 파일·실제 바이어 기록·비밀 인증값을 이 지식 정리 커밋에 포함하지 않는다. 이 문서 저장은 재고 조회·사진 편집·게시물 변경·예약 실행을 시작하라는 지시가 아니다.
