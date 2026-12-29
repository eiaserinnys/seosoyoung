---
title: cloudflare-r2-worker-deploy
description: '프로젝트 독립적인 Cloudflare R2·Worker 발행의 준비·검증·실행 공통 스킬. "Worker 배포", "R2
  불변 릴리스", "current.json 원자 교체" 요청 시 사용. status·dry-run은 읽기 경로, 실배포·리소스 생성은 production-safety
  경계 확인 후에만.

  '
tags:
- skill
- common-skill
- cloudflare
- r2
- worker
- skill-body
source_path: skills/cloudflare-r2-worker-deploy
id: pub_71e80e0cbc40
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:28.320Z'
---

# 범용 Cloudflare R2와 Worker 발행

## 적용 조건

프로젝트 고유 값을 모두 인자로 넘겨 Cloudflare R2 버킷, Worker, custom domain, GitHub Actions 연결을 조회하거나 배포할 때 사용한다. `pages` 프로젝트 전용 데이터 이전과 bridge 전환은 `pages-cloudflare-deploy`를 쓴다.

## 정본

- 운영 스크립트: `$AGENT_COMMON_FILES_DIR/skills/cloudflare-r2-worker-deploy/scripts/cloudflare_deploy.py`
- 불변 릴리스 스크립트: `$AGENT_COMMON_FILES_DIR/skills/cloudflare-r2-worker-deploy/scripts/r2_release.py`
- 구현 모듈: `$AGENT_COMMON_FILES_DIR/lib/cloudflare_deploy.py`, `$AGENT_COMMON_FILES_DIR/lib/r2_release.py`
- 로컬 `SKILL.md`를 만들지 않는다(이 atom 카드가 정본).

## 공통 인자

`cloudflare_deploy.py`에는 `--repo`, `--github-repo`, `--zone-name`, `--hostname`, `--worker-service`, `--r2-bucket`, `--wrangler-config`, `--cloudflare-vault-path`를 모두 명시한다(코드에 프로젝트 기본값 금지).

자격증명은 `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN` 환경변수를 우선하고, 없으면 지정한 Vault 경로의 `account_id`, `token`을 읽는다(비어 있으면 즉시 실패).

## 안전 게이트

1. 대상 리포와 wrangler config 실존 확인.
2. `status`로 zone, hostname의 Worker domain, DNS record, R2 bucket 조회.
3. Worker 변경 전 `deploy --dry-run` 실행.
4. `ensure-bucket`, `set-github-secrets`, 실 `deploy`, `ensure-worker-domain`은 사용자 요청 시에만 실행.
5. 기존 DNS record 삭제는 `ensure-worker-domain --delete-dns-conflicts` 명시 시에만 허용(충돌 시 임의 삭제 금지).
6. 서비스 재시작, Haniel 배포, Cloudflare 배포는 별개 권한으로 `production-safety` 사용자 요청 범위를 각각 확인.

## 상태 조회와 dry-run

```bash
S="$AGENT_COMMON_FILES_DIR/skills/cloudflare-r2-worker-deploy/scripts/cloudflare_deploy.py"
python3 "$S" \
  --repo .projects/{repo}--{branch-slug} \
  --github-repo {owner}/{repo} \
  --zone-name {zone} \
  --hostname {hostname} \
  --worker-service {service} \
  --r2-bucket {bucket} \
  --wrangler-config {path/to/wrangler.toml} \
  --cloudflare-vault-path {vault/path} \
  status

python3 "$S" {동일 인자} deploy --dry-run
```

`status` 출력은 resource metadata만 포함하며 token/secret 값은 출력하지 않는다.

## 불변 R2 릴리스

발행 디렉터리는 운영 계약인 `manifest.json`, `current.json`과 앱/데이터 객체를 가진다.

```bash
R="$AGENT_COMMON_FILES_DIR/skills/cloudflare-r2-worker-deploy/scripts/r2_release.py"
python3 "$R" --release-dir {release-dir} --bucket {bucket} --dry-run
python3 "$R" --release-dir {release-dir} --bucket {bucket}
```

실 발행 순서(고정):
1. `current.json` 제외 파일을 `releases/{release_id}/...`에 업로드.
2. 각 객체를 다시 내려받아 로컬 SHA-256과 대조.
3. 동일 불변 키에 다른 내용이 있으면 덮어쓰지 않고 실패.
4. 전체 일치 및 로컬 manifest checksum/포인터 계약 확인 후 `current.json`을 마지막 단일 PUT으로 교체(이전 실패 시 기존 `current.json` 미변경).

## 완료 검증

- 대상 프로젝트 테스트, 타입 검사, 빌드
- Worker `deploy --dry-run`
- R2 release `--dry-run`에서 `current.json` 교체가 마지막 줄인지 확인
- mutation 미실행 시 `status` 결과만 보고(생성/배포 주장 금지)
- 실제 발행 시 immutable object checksum과 최종 public GET 별도 확인
