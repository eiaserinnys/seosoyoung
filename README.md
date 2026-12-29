# seosoyoung

Atom의 규칙, 스킬, 카탈로그를 읽어 공개용 마크다운과 지식 그래프를 만듭니다. Python 3.11 이상과 PyYAML 6 이상을 사용합니다.

## 준비

```sh
python3 -m pip install .
```

라이브 조회에는 ATOM_API_KEY가 필요합니다. 서버 주소는 --atom-url, ATOM_SERVER_URL, ATOM_API_URL 순으로 읽습니다. 자식 목록이 빠진 노드는 하위 목록을 재귀 조회합니다. 스냅샷은 중첩 JSON 트리, 노드 배열 또는 parent_node_id로 연결한 JSONL 파일입니다. 비공개 참조까지 판별하려면 전체 트리를 사용하세요.

## 제외 표시

```sh
seosoyoung-export mark --from-file .local/ids.txt --dry-run
```

파일에는 노드 ID나 카드 ID를 공백 또는 줄바꿈으로 구분합니다. --node-ids와 --card-ids로 직접 지정할 수도 있습니다. 대상을 확인한 뒤 --dry-run을 빼면 기존 태그에 no-export를 추가합니다. 버전 충돌 시 최신 트리를 다시 확인하세요. 이미 표시한 카드는 건너뜁니다. 같은 카드의 링크와 하위 트리도 공개 대상에서 빠집니다.

## 내보내기

```sh
seosoyoung-export export --config config/export.yaml --snapshot .local/tree.jsonl --out staging --report-dir reports --redaction-rules .local/redaction.yaml
```

공개 문서, 변경 목록, 그래프는 노드 ID 앞에 `seosoyoung-pub:`를 붙여 SHA-256으로 해시하고 앞 12자리를 취한 `pub_` ID를 공유합니다. 병합된 카드와 심볼릭 링크는 같은 문서를 가리킵니다. 원본 ID 대응표와 제외 목록을 담은 reports/sanitization.json은 로컬에만 보관하세요.

선택 옵션 `--redaction-rules`로 로컬 YAML을 지정합니다. 문서 경로에 맞는 절과 줄을 지우고 치환을 순서대로 적용합니다. 제목과 배열을 포함한 메타데이터도 그래프 생성 전에 정제합니다. `uses`는 공개 호출 간선에만 반영합니다.

```yaml
strip_sections: [{path_glob: "*", heading_regex: "^내부 메모$"}]
strip_lines: [{path_glob: "*", regex: "^초안"}]
replacements: [{path_glob: "*", regex: "시안", replace: "예시", ignore_case: false}]
drop_tags: ["^초안"]
drop_frontmatter_keys: [sample_cues]
```

라이브 조회 시 --snapshot을 생략합니다. 다음 실행부터 --prev-manifest staging/data/manifest.json을 추가하면 직전 검토 상태를 이어받습니다. docs/INDEX.md에서 문서를 찾을 수 있습니다. data/manifest.json은 노드별 최종 문서 해시와 심사 결과를 담습니다. 삭제 목록은 reports/incremental-report.json과 같은 이름의 마크다운에서만 확인합니다.

## 검사와 직접 검토

```sh
seosoyoung-export screen --export-dir staging --report-dir reports --all --skip-jev
```

먼저 로컬에서 검사합니다. config/blocklist.example.yaml을 복사해 카테고리별 문자열과 regex 항목을 작성하고 --blocklist config/blocklist.local.yaml로 지정할 수 있습니다. 최초 공개 전 전체 문서를 직접 읽고 민감한 카드는 제외한 뒤 다시 내보내세요.

```sh
seosoyoung-export screen --export-dir staging --report-dir reports --all
```

이 명령은 문서를 TypeSafe에 전송합니다. TYPESAFE_API_KEY를 설정하세요. TYPESAFE_API_URL로 요청 주소를 지정할 수 있습니다. 기본 병렬 수는 4입니다. 다음 실행에서는 --all 대신 --incremental로 추가하거나 수정한 문서만 채점합니다. 내보내기부터 같은 로컬 리포트 폴더를 사용하세요.

reports/screening-report.md와 JSON에서 10점 만점에 5점 이상인 문서와 점수에 관계없이 1차 검사에 걸린 모든 문서를 확인합니다. 직접 검토한 이번 판의 승인 ID만 로컬 YAML에 기록하세요.

```yaml
approved_ids: []
```

```sh
seosoyoung-export verify --export-dir staging --screening-report reports/screening-report.json --approvals .local/approvals.yaml
```

기존 approved_node_ids 키도 공개 ID 목록으로 읽습니다. verify에 --blocklist를 지정하면 그래프 제목, 요약, 태그도 검사하고 적중 시 승인이 있어도 차단합니다. 미채점, 미승인 판정 대상, 비밀 토큰, 원본 ID 노출, 문서 변경이나 그래프 오류가 있으면 실패합니다. 승인할 항목이 없으면 --approvals를 생략합니다. 검증 후 공개 대상은 staging 아래 docs와 data입니다. 보고서와 스냅샷은 로컬에 보관하세요.

## 그래프 형식

data/graph.json의 schemaVersion은 1.1입니다. generatedAt과 repo는 생성 시점과 원본 저장소를, stats와 categories는 노드와 연결 수 및 분류를 나타냅니다. nodes에는 문서 ID, 제목, 요약, 태그, 경로와 URL, 부모와 깊이, 글자 수와 연결 수가 있습니다. edges는 source와 target을 잇고 type과 label을 제공합니다. hierarchy는 계층, reference는 문서 참조, skill_call은 스킬 호출, catalog_use는 카탈로그 사용입니다.

노드의 loadMode는 always, scoped, on_demand, catalog 중 하나입니다. profiles는 기본 바인딩 목록이고 frontmatterChars는 제목과 설명 길이의 합입니다. 카탈로그는 선택적으로 catalogMeta에 axis, appliesTo, sampleCues를 담습니다.

최상위 profiles에는 상속을 반영한 상시 규칙, 조건부 규칙, 고정 스킬, 확장 스킬 ID 목록이 있습니다. 초기 주입량은 상시 규칙 본문과 고정 스킬 인덱스의 합입니다. presentationScenarios의 각 단계는 누적 activeNodeIds와 실제 연결인 activeEdges를 담습니다. loadedChars는 활성 본문과 아직 열지 않은 고정 스킬 인덱스의 합이며 savedRatio는 전체 공개 본문 길이(totalPublicChars) 대비 절약 비율입니다.
