---
title: blog-images
description: '서재 블로그 글의 이미지와 다이어그램 공용 절차: 원문 이미지 수집과 R2 업로드, 공개 URL과 캡션, 커버와 OG 선정,
  치비 서소영 삽화, 서재 테마 연동형 반응형 인라인 SVG 다이어그램. 다이제스트와 인사이트 아티클에 그림이나 아키텍처 도식을 넣을 때 사용한다.
  발행과 frontmatter 두 키는 blog-publish.

  '
tags:
- skill
- common-skill
- blog-images
- skill-body
- SKILL.md
source_path: skills/blog-images
id: pub_9f2c05d32c74
category: skill
subcategory: common
updated_at: '2026-12-28T08:26:33.710Z'
---

# blog-images

서재 블로그 글(다이제스트, 인사이트 아티클)에 들어가는 이미지와 도식의 공용 절차다. frontmatter 커버 두 키, og:image 확인, 발행 스크립트는 `blog-publish`가 맡는다.

## 부르는 글 스킬이 정하는 값

- 원문 이미지를 본문에 인용하는 것이 기본인지
- 커버의 기본 출처(원문 이미지 우선 vs 치비 서소영 기본)
- 「글이 많은 구간의 치비 삽화」 적용 여부와 본문 삽화 밀도
- 원자료와 치비 삽화의 출처 위치(캡션, 각주, 출처 절)

## 미디어 정본: R2 버킷 `<media-bucket>`

다이제스트와 인사이트 아티클의 미디어 정본은 **R2 버킷 `<media-bucket>`**(공개 도메인 `img.seosoyoung.eiaserinnys.me`, 자격증명 비밀 저장소)다. 이미지는 git으로 관리하지 않는다. `html-publish` 임시 HTML 초안은 별개 버킷(`<draft-bucket>`)을 쓰므로 혼동하지 않는다.

## 원문 이미지 인용

1. 페치한 마크다운에서 이미지 URL을 추출한다(`grep -oP '!\[[^\]]*\]\(\K[^)]+'`).
2. 본문에 필요한 이미지를 `$SCRATCH_WORKSPACE_DIR/.local/blog-images/{slug}/`에 다운로드한다(아래 서브에이전트 위임 권장).
3. `$AGENT_COMMON_FILES_DIR/lib/upload_blog_images.py`(dry-run 지원)로 R2 `<media-bucket>`의 `images/{slug}/` 키에 올린다. 기존 이미지를 교체할 때는 캐시 충돌 방지를 위해 다른 파일명을 쓴다.
4. 본문에서 `![설명](https://img.seosoyoung.eiaserinnys.me/images/{slug}/{filename})` 절대 공개 URL로 참조한다. 루트 상대 경로 `/images/...`는 발행 스크립트가 차단한다.
5. 라이선스 명시 자료(논문, CC 이미지)는 캡션에 출처와 라이선스를, 출처가 모호하면 원문 URL을 단다.
6. 수집 이미지 중 한 장을 커버로 고르고 그 한 장은 본문에서 뺀다.

```bash
STAGE="$SCRATCH_WORKSPACE_DIR/.local/blog-images/{slug}"
mkdir -p "$STAGE"
grep -oP '!\[[^\]]*\]\(\K[^)]+' .local/tmp/article.md | sort -u
curl -sSL -o "$STAGE/fig1.png" "{원본 이미지 URL}"
```

### 이미지와 캡션 붙여 쓰기

블로그 본문에 이미지와 캡션을 넣을 때는 이미지 마크다운(`![대체 텍스트](이미지 URL)`) 바로 다음 줄에 빈 줄 없이 기울임 캡션(`*캡션*`)을 붙여 쓴다. 각주가 붙는 캡션은 `*캡션*[^1]`처럼 별표 밖에 두면 `display: block`인 `<em>` 아래 새 줄 왼쪽 끝에 각주 번호만 떨어지므로, `*캡션[^1]*`처럼 각주를 별표 안쪽에 넣어 붙여 쓴다.

까닭: `seosoyoung-blog`의 `assets/css/30-post.css`가 `.post-content p > img + em` 선택자(13px 보조 색, 가운데 정렬, 일반체, 8px 간격)로 캡션을 꾸민다. 이미지와 캡션 사이에 빈 줄이 들어가면 `<p>`가 분리되어 캡션 스타일이 적용되지 않고 18px 본문 기울임으로 렌더링된다.

올바른 예:

```markdown
![대체 텍스트](이미지 URL)
*캡션*
```

잘못된 예(빈 줄 때문에 `<p>`가 분리된다):

```markdown
![대체 텍스트](이미지 URL)

*캡션*
```

## 커버와 OG 이미지

수집한 원문 이미지나 생성한 치비 삽화가 있는 글은 반드시 한 장을 커버로 두고 frontmatter에 `cover.image`, `cover.alt`, `images` 첫 항목을 등록한다. 이미지는 준비했는데 커버를 비워 두지 않는다(순수 텍스트 글만 생략).



- **본문 중복 금지**: PaperMod가 상단에 `cover.image`를 그리므로 커버로 고른 이미지를 본문에 다시 넣지 않는다. 대체 텍스트는 `cover.alt`에 적는다.
- **대표 이미지 선정 기준**: (1) 인물 얼굴이나 핵심 도식이 있는 컷 우선, (2) 본문 첫 이미지가 자연스러우면 커버로 올리고 본문에서 제거, (3) 아래 OG 카드 세로 칸 잘림을 고려해 핵심부가 가로 중앙 절반 안에 있는 그림 선택.

### 글 OG 카드

쓴 글과 읽은 글의 OG 이미지는 블로그 빌드가 자동 생성한다(글마다 별도 OG 파일을 만들지 않는다).

- 규격: 1200x630 흰 바탕. 왼쪽에 서재 이름, 종류, 대분류, 날짜, 제목. 오른쪽 480x630 칸에 커버(커버 없으면 제목만). 1면과 비글 페이지는 최근 커버 6칸 OG, 갤러리는 그림 자체를 OG로 쓴다.
- 템플릿과 스크립트: 블로그 리포 `layouts/partials/og/`, `scripts/og/`.
- **커버 자르기**: 기본은 Hugo 자동 자르기(Smart). 서소영 얼굴이나 주제 대상이 오른쪽 칸에서 잘리면 frontmatter `cover` 아래에 `og_focus: "72%"`처럼 가로 백분율을 지정한다(썸네일용 `cover.focus`와 별개 키). 치비 커버 제작 시 핵심 피사체를 가로 중앙 절반 안에 둔다.
- **발행 확인**: 배포 후 공개 페이지 `og:image`(`.../og/canvas_hu_*.jpg`)를 열어 잘림과 글자 깨짐(네모)을 본다. 제목 글리프 누락은 `python3 scripts/og/check_glyphs.py content/{section}/{slug}.md`로 검사한다.

## 이미지 수집과 마진 검증: 서브에이전트 위임 (권장)

다운로드 실패 재시도와 `check_image_margins.py`(`$AGENT_COMMON_FILES_DIR/skills/digest-post/scripts/check_image_margins.py`) 마진 경고 수정 루프는 소넷 서브에이전트에 위임한다.

```python
Agent(
    description="원문 이미지 수집 + 마진 검증",
    subagent_type="general-purpose",
    model="sonnet",
    prompt=f"""
서재 블로그 글 본문에 인용할 원문 이미지를 다운로드하고 마진 검증까지 완료하라.

slug: {slug}
캐시 마크다운: {cache_path}
다운로드 위치: $SCRATCH_WORKSPACE_DIR/.local/blog-images/{slug}/
사용할 이미지 URL 목록:
{selected_image_urls}

수행 절차:
1. mkdir -p $SCRATCH_WORKSPACE_DIR/.local/blog-images/{slug}
2. 각 URL을 `curl -sSL -A "Mozilla/5.0" -o {{경로}} {{URL}}`로 다운로드. 실패 시 User-Agent 변경, Referer 추가, 원문 페이지 재추출로 최대 3회 재시도 후 실패 시 'failed' 표시.
3. python $AGENT_COMMON_FILES_DIR/skills/digest-post/scripts/check_image_margins.py $SCRATCH_WORKSPACE_DIR/.local/blog-images/{slug}/
4. 경고 시: 과잉여백 -> ImageMagick `convert -trim +repage`, 클립 -> 다른 해상도 재다운로드, 비대칭 -> 한쪽 추가 trim 후 재검증.
5. 보고 양식(raw 출력 제외):
   - 다운로드 성공: [파일명...]
   - 다운로드 실패: [(url, reason)...]
   - 마진 수정 적용: [파일명 (조치)...]
   - 최종 검증 통과 여부: PASS / FAIL (사유)
"""
)
```

보고를 받은 뒤 `upload_blog_images.py`로 R2에 올리고 성공 파일만 본문에 참조한다.

## 치비 서소영 삽화

1. 논점이나 사건을 직접 설명하는 재사용 가능한 원문 이미지를 우선한다.
2. 적합한 원문 이미지가 없거나, 글이 많은 구간이 남거나, 글 스킬이 치비 커버를 기본으로 정했거나, 사용자가 요청하면 `generate-chibi-seosoyoung`을 발동해 장면 계획, 생성, 시각 검증, 배치 절차를 수행한다.
3. 장면은 섹션의 주장, 사건, 관계를 구체적으로 그린다(장식용 포즈 금지).
4. 사용자가 이미지 생성 금지 또는 원문 이미지만 사용을 명시하면 생성하지 않는다.

```link
call: generate-chibi-seosoyoung
when: 2번 조건에 해당할 때 (적합한 이미지가 없거나, 글이 많은 구간이 남거나, 치비 커버가 기본이거나, 사용자가 요청하면)
```

치비 커버를 쓰는 글은 `01-cover.png`를 `cover.image`와 `images`에 등록하고 본문에는 `02-` 이후만 넣는다. 본문 삽화도 `$SCRATCH_WORKSPACE_DIR/.local/blog-images/{slug}/`에 모아 R2에 올리며 스타일 출처 각주는 치비 스킬 형식을 따른다.

### 색과 빛

치비 커버와 삽화는 정본 화풍(순백 배경, 하늘색 단일 포인트)을 따르므로 `color-palette`와 `lighting-setup`을 쓰지 않는다. 사용자가 치비가 아닌 화풍을 지정하면 `gpt-image-gen`의 색과 빛, 표정과 구도 지정 순서를 따른다. 글에 넣을 HTML 시각 자료는 `html-make` 「그림의 배색과 조명」을 따른다.



```link
call: html-make
when: 글에 넣을 HTML 시각 자료를 만들 때
note: 「그림의 배색과 조명」
```

### 글이 많은 구간의 치비 삽화

적용 여부는 부르는 글 스킬이 정하며, 적용 대상이면 원문 이미지가 있는 글에도 적용한다.

- **기준**: 그림이나 표 없이 본문 글이 **1,200자**를 넘게 이어지는 구간마다 치비 삽화 1장을 넣는다(3줄 요약, 출처 절, 캡션 제외, 표는 쉼표로 계산).
- **위치와 장면**: 그림으로 옮길 주장이나 사건 문단 바로 뒤에 배치하며, 한 글 안에서 같은 포즈와 소품을 반복하지 않고 치비 시각 검증을 통과시킨다.
- **파일명**: 원문 이미지와 겹치지 않게 `chibi-01-<장면>.png`부터 매긴다.
- **용량**: 1536x1024 PNG는 96색 팔레트 양자화(`Image.quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)`)로 600~750KB대로 줄인다.
- **캡션과 출처**: 치비 삽화에는 캡션을 달지 않고 장면을 `alt`에 구체적으로 적는다. 출처 절에 `"치비 서소영 삽화 N장은 「느낌적인 느낌을 숫자로 옮기는 일」의 치비 서소영 라인아트를 참조해 gpt-image-2.5-flare로 따로 생성했다"`를 한 번 적는다.
- **가장자리**: 소품이나 잉크가 가장자리에 닿으면 재생성하거나 3:2 비율을 유지한 채 잘라 낸다(캔버스 여백 덧대기 금지).
- **구간 길이 측정**: 초안과 삽화 삽입 뒤 아래 코드로 최댓값이 1,200자 이하인지 확인한다.

```python
# python measure_runs.py content/{section}/{slug}.md
import re, pathlib, sys
src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
body = src.split("\n---\n", 1)[1].split("\n## 출처")[0]
if "## 3줄 요약" in body:
    rest = body.split("## 3줄 요약", 1)[1]
    body = rest[rest.find("\n## "):]
run, runs = 0, []
for line in body.splitlines():
    if line.startswith(("![", "{{< figure", "|")):
        runs.append(run); run = 0; continue
    if line.startswith("*") and line.endswith("*"):
        continue
    run += len(re.sub(r"\[\^[^\]]+\]|[*#>`]", "", line).strip())
runs.append(run)
print("구간별 글자 수:", [r for r in runs if r], "최대:", max(runs))
```

## 서재 테마 연동형 반응형 인라인 SVG 다이어그램

시스템 아키텍처, 조립 흐름, 데이터 파이프라인 도식은 외부 이미지나 ASCII 박스 대신 서재 테마 CSS 변수를 참조하는 반응형 인라인 `<figure>` + `<svg>` 쌍으로 작성한다.

### 1. 서재 테마 CSS 토큰 직결 (HEX 하드코딩 금지)

- 캔버스와 내부 배경: `fill="var(--bg-2)"` (바깥 테두리 `var(--rule)`는 테마 CSS가 처리).
- 일반 그룹과 노드: 그룹 `fill="var(--bg-2)" stroke="var(--rule)" stroke-width="1"`, 노드 `fill="var(--bg)" stroke="var(--rule-strong)" stroke-width="1.5"`(보조 `stroke="var(--rule)" stroke-width="1"`), 직각 또는 `rx="2"` 이하.
- 강조 상자(`include`, `pick` 등): `fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"`, 내부 라벨 `fill="var(--accent-ink)"`, 화살표 `var(--accent)`.
- 지연 호출과 선택 분기(`call` 등): `fill="var(--bg)" stroke="var(--ink-2)" stroke-width="1" stroke-dasharray="3,3"`.
- 타이포그래피와 화살표: 산문 `font-family="var(--sans)"`(제목 `font-weight="700"`), 코드 `font-family="var(--mono)"`. 주 텍스트 `var(--ink)`, 보조 `var(--ink-2)`, 강조 상자 밖 라벨 `var(--accent)`. `<defs>`에 기본(`var(--ink-2)`)과 강조(`var(--accent)`) `<marker>` 정의.

### 2. 데스크톱 가로 + 모바일 세로 이중 SVG (필수)

- 하나의 `<figure class="blog-diagram">` 안에 데스크톱용(`.diagram-svg-desktop`, `viewBox="0 0 720 H_desk"`, 글자 **13px 이상**)과 모바일용(`.diagram-svg-mobile`, `viewBox="0 0 350 H_mob"`, 세로 1열 스택, 글자 **15px 이상**, 360px 뷰포트 스크롤바 여백 포함 실효 13px 하한 충족) 두 SVG를 함께 둔다.
- 전환 규칙은 테마 CSS(`assets/css/30-post.css`의 `.blog-diagram`, 본문 폭 720px 기준 전환, 모바일 최대 400px / 1.15배 제한)가, 캡션 스타일은 `.post-content figcaption`이 맡는다. 글에 `<style>`을 복사하거나 `<figcaption>`에 인라인 `style` 속성을 넣지 않고, 클래스 이름(`blog-diagram`, `diagram-svg-desktop`, `diagram-svg-mobile`)을 바꾸지 않는다.

### 3. Goldmark Raw HTML 파손 방지

- **`<figure>` 시작 줄부터 `</figure>` 끝 줄까지 빈 줄과 HTML 주석(`<!-- ... -->`)을 단 하나도 넣지 않는다.**(Goldmark가 HTML 블록을 닫아 `<svg>`가 깨짐)

### 4. 여백 검증과 X Articles 변환

- 상자 안 텍스트 우측 안쪽 여백을 최소 `12px` 이상 남긴다. Hugo 빌드 후 데스크톱(`1440x900`)과 모바일(`390x844`) 라이트/다크 모드를 확인하고, 리포의 `scripts/verify_article_ui.py`로 A16 기준(1440~360 뷰포트 실효 글자 크기 13px 이상, 모바일 배율 1.15 이하, 캡션 인라인 스타일 없음, 넘침과 겹침 없음)을 통과시킨다.
- X Articles 변환 시에는 `.diagram-svg-desktop`을 `device_scale_factor=2`(`1440px` 폭) PNG로 캡처해 R2(`images/{slug}/00-diagram.png`)에 올리고 `<figure>` 블록을 `![도식 설명](공개 URL)`과 `*캡션*`으로 치환한다.

````markdown
<figure class="blog-diagram">
<svg class="diagram-svg-desktop" viewBox="0 0 720 240" role="img" aria-label="도식 제목과 흐름 설명" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="var(--ink-2)"/></marker>
    <marker id="arr-acc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="var(--accent)"/></marker>
  </defs>
  <rect width="720" height="240" fill="var(--bg-2)"/>
  <rect x="20" y="20" width="210" height="200" fill="var(--bg)" stroke="var(--rule-strong)" stroke-width="1.5"/>
  <text x="34" y="44" font-family="var(--sans)" font-size="13" font-weight="700" fill="var(--ink)">1. 입력 단계</text>
  <rect x="255" y="20" width="210" height="200" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="269" y="44" font-family="var(--mono)" font-size="13" font-weight="700" fill="var(--accent)">2. 런타임 처리</text>
  <line x1="230" y1="120" x2="251" y2="120" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-acc)"/>
</svg>
<svg class="diagram-svg-mobile" viewBox="0 0 350 380" role="img" aria-label="도식 제목과 흐름 설명 (모바일)" xmlns="http://www.w3.org/2000/svg">
  <rect width="350" height="380" fill="var(--bg-2)"/>
  <rect x="16" y="16" width="318" height="150" fill="var(--bg)" stroke="var(--rule-strong)" stroke-width="1.5"/>
  <text x="30" y="40" font-family="var(--sans)" font-size="15" font-weight="700" fill="var(--ink)">1. 입력 단계</text>
</svg>
<figcaption>도식 캡션: 핵심 흐름을 한 문장으로 요약한다.</figcaption>
</figure>
````

## 무거운 검증 (hub-node 노드)

이미지 생성과 마진 검증 배치처럼 무거운 명령은 공통 규칙 `heavy-work-lock.md`의 runner로만 실행한다. 다른 노드에서는 이 절을 건너뛴다.

