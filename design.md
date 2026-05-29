# 노을테크 홈페이지 디자인 가이드
## 토스(Toss) 디자인 시스템 분석 및 적용

> 토스 앱의 디자인 시스템(TDS)을 분석하고, 노을테크 브랜드 홈페이지에 적용한 디자인 원칙과 토큰을 정의합니다.

---

## 1. 토스(Toss) 디자인 시스템 분석

### 1.1 브랜드 철학

토스는 **"복잡한 금융을 단순하게"** 라는 철학 아래 디자인 시스템(TDS, Toss Design System)을 구축했습니다.
핵심 가치는 **명확성(Clarity)**, **신뢰(Trust)**, **속도(Speed)**, **제어감(Control)** 4가지입니다.

- **명확성**: 복잡한 정보를 이해하기 쉽게 단순화
- **신뢰**: 중요한 행동 앞에서 망설임을 줄이는 UX
- **속도**: 사용자가 빠르게 목표를 달성하도록 지원
- **제어감**: 무슨 일이 일어나고 있는지, 다음에 무엇을 해야 하는지 항상 명확하게

---

### 1.2 색상 시스템 (Color System)

#### 브랜드 컬러

| 이름 | 용도 | HEX | RGB |
|------|------|-----|-----|
| **Toss Blue** | 핵심 브랜드 컬러, CTA 버튼, 링크, 강조 | `#0064FF` | R0 G100 B255 |
| **Toss Gray** | 다크 배경, 텍스트 (다크 테마) | `#202632` | R32 G38 B50 |

**선정 이유**: 토스 블루(`#0064FF`)는 흰 배경과 검은 배경 모두에서 명확하게 인지되는 블루입니다.
유럽·북미에서 파란색은 신뢰와 권위를 상징하며, 핀테크에서 가장 많이 선택되는 컬러입니다.

#### 서포팅 컬러

| 이름 | HEX | 용도 |
|------|-----|------|
| Blue-50 | `#EBF3FF` | 배경 강조, 태그 배경 |
| Blue-100 | `#C2D8FF` | 테두리, 아이콘 배경 |
| Blue-500 | `#0064FF` | Primary (토스 블루) |
| Blue-600 | `#0050D0` | Hover 상태 |
| Blue-700 | `#003EA0` | Active/Pressed 상태 |

#### 그레이 스케일

| 이름 | HEX | 용도 |
|------|-----|------|
| Gray-50 | `#F9FAFB` | 페이지 배경 (라이트 섹션) |
| Gray-100 | `#F2F4F6` | 카드 배경, 인풋 배경 |
| Gray-200 | `#E5E8EB` | 구분선, 테두리 |
| Gray-400 | `#9EA7AD` | 플레이스홀더, 비활성 텍스트 |
| Gray-600 | `#6B7684` | 보조 텍스트 |
| Gray-800 | `#333D4B` | 본문 텍스트 |
| Gray-900 | `#191F28` | 헤딩, 강조 텍스트 |

#### 시맨틱 컬러

| 이름 | HEX | 용도 |
|------|-----|------|
| Success Green | `#1FC48E` | 성공, 완료, 긍정 지표 |
| Warning Orange | `#FF6B00` | 경고, 주의 |
| Error Red | `#FF4D4F` | 오류, 실패 |

---

### 1.3 타이포그래피 (Typography)

#### 폰트 패밀리

토스는 **Toss Product Sans** (자체 폰트)를 사용합니다.
홈페이지에서는 가장 유사한 공개 한글 폰트인 **Pretendard**를 적용합니다.

```css
font-family: 'Pretendard', -apple-system, BlinkMacSystemFont,
             'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif;
```

#### 타입 스케일

| 단계 | 크기 | 두께 | Line Height | 용도 |
|------|------|------|-------------|------|
| Display XL | 56px | 800 | 1.2 | 히어로 메인 헤드라인 |
| Display L | 44px | 700 | 1.25 | 섹션 주요 헤딩 |
| Display M | 32px | 700 | 1.3 | 서브 헤딩 |
| Title L | 24px | 700 | 1.4 | 카드 제목 |
| Title M | 20px | 600 | 1.4 | 소제목 |
| Body L | 18px | 400 | 1.6 | 본문 (중요) |
| Body M | 16px | 400 | 1.6 | 본문 (일반) |
| Body S | 14px | 400 | 1.5 | 캡션, 레이블 |
| Caption | 12px | 400 | 1.5 | 작은 보조 텍스트 |

#### 타이포그래피 원칙

1. **최소화**: 화면당 핵심 정보만 노출, 인지 부하 최소화
2. **위계**: 크기와 두께로 중요도 명확하게 구분
3. **가독성 우선**: 충분한 line-height, 적절한 letter-spacing

---

### 1.4 간격 시스템 (Spacing System)

8px 기본 단위의 **8-Point Grid System** 적용.

| 토큰 | 값 | 용도 |
|------|-----|------|
| space-2 | 2px | 미세 조정 |
| space-4 | 4px | 아이콘-텍스트 간격 |
| space-8 | 8px | 소형 패딩 |
| space-12 | 12px | 인라인 요소 간격 |
| space-16 | 16px | 기본 패딩 (버튼, 인풋) |
| space-20 | 20px | 카드 내부 패딩 |
| space-24 | 24px | 섹션 내부 간격 |
| space-32 | 32px | 컴포넌트 간격 |
| space-48 | 48px | 섹션 간격 (모바일) |
| space-64 | 64px | 섹션 간격 (데스크톱) |
| space-96 | 96px | 대형 섹션 패딩 |

---

### 1.5 형태 & 그림자 (Shape & Elevation)

#### Border Radius

| 토큰 | 값 | 용도 |
|------|-----|------|
| radius-xs | 4px | 태그, 뱃지 |
| radius-sm | 8px | 버튼, 인풋, 소형 카드 |
| radius-md | 12px | 중형 카드 |
| radius-lg | 16px | 카드, 모달 |
| radius-xl | 24px | 대형 카드, 히어로 요소 |
| radius-full | 9999px | 필 버튼, 아바타 |

#### Shadow (Elevation)

```css
/* Level 1 - 카드 기본 */
box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);

/* Level 2 - 카드 호버 */
box-shadow: 0 8px 24px rgba(0, 0, 0, 0.10);

/* Level 3 - 드롭다운, 팝업 */
box-shadow: 0 16px 40px rgba(0, 0, 0, 0.14);

/* Blue Glow - CTA 버튼 호버 */
box-shadow: 0 8px 24px rgba(0, 100, 255, 0.30);
```

---

### 1.6 핵심 UI 컴포넌트 패턴

#### 버튼 (Button)

```
Primary CTA:
  - Background: #0064FF
  - Text: #FFFFFF, 16px/600
  - Radius: 12px
  - Padding: 16px 28px
  - Hover: Background #0050D0, shadow blue glow

Secondary:
  - Background: #EBF3FF
  - Text: #0064FF, 16px/600
  - Radius: 12px

Ghost:
  - Border: 1.5px solid #E5E8EB
  - Text: #333D4B
```

#### 카드 (Card)

토스의 카드는 `divider-based` + `card-based` 혼용을 활용합니다.

```
Standard Card:
  - Background: #FFFFFF
  - Radius: 20px
  - Shadow: Level 1 (기본), Level 2 (호버)
  - Padding: 28px 32px
  - Hover: transform: translateY(-4px)
  - Transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1)
```

#### 내비게이션 (Navigation)

```
Header:
  - Position: fixed, top: 0
  - Background: rgba(255,255,255,0.85), backdrop-filter: blur(20px)
  - Border-bottom: 1px solid rgba(0,0,0,0.06)
  - Height: 64px
```

---

### 1.7 인터랙션 & 모션 (Interaction & Motion)

토스는 모션을 통해 **자연스러운 터치 반응**을 구현합니다.

#### Easing Curves

```css
/* Standard - 일반 UI 전환 */
transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);

/* Decelerate - 화면 진입 */
transition-timing-function: cubic-bezier(0.0, 0.0, 0.2, 1);

/* Accelerate - 화면 이탈 */
transition-timing-function: cubic-bezier(0.4, 0.0, 1, 1);
```

#### Duration

| 단계 | 시간 | 용도 |
|------|------|------|
| Instant | 100ms | 버튼 클릭 피드백 |
| Fast | 200ms | 호버 상태 전환 |
| Normal | 300ms | 카드, 드롭다운 |
| Slow | 500ms | 페이지 전환, 스크롤 리빌 |

#### Glass Morphism Effect (토스 특유의 Glass-like 효과)

```css
backdrop-filter: blur(20px);
background: rgba(255, 255, 255, 0.85);
border: 1px solid rgba(255, 255, 255, 0.6);
```

---

### 1.8 레이아웃 시스템

#### 그리드

- **데스크톱**: 최대 너비 `1200px`, 좌우 패딩 `80px`, 12 컬럼
- **태블릿**: 최대 너비 `768px`, 좌우 패딩 `32px`, 8 컬럼
- **모바일**: 전체 너비, 좌우 패딩 `20px`, 4 컬럼

#### 섹션 구조 패턴

```
섹션 헤더: 레이블 (컬러 배지) → H2 → 서브텍스트
섹션 간격: padding 96px 0 (데스크톱), 64px 0 (모바일)
배경 교대: #FFFFFF → #F9FAFB → #FFFFFF
```

---

## 2. 노을테크 브랜드 적용

### 2.1 브랜드 컬러 정의

노을테크는 토스 블루(`#0064FF`)를 Primary로 채택하되,
"노을(Sunset)"의 정체성을 담기 위해 **Accent Orange** (`#FF6B35`)를 보조 컬러로 추가합니다.

| 토큰 | 값 | 설명 |
|------|-----|------|
| `--primary` | `#0064FF` | 노을AI 핵심 CTA, 링크 |
| `--primary-hover` | `#0050D0` | 버튼 호버 |
| `--accent` | `#FF6B35` | 노을 오렌지 (브랜드 포인트) |
| `--dark` | `#202632` | 다크 섹션 배경 |
| `--text-primary` | `#191F28` | 주요 텍스트 |
| `--text-secondary` | `#6B7684` | 보조 텍스트 |
| `--bg-base` | `#FFFFFF` | 기본 배경 |
| `--bg-subtle` | `#F9FAFB` | 연한 섹션 배경 |
| `--border` | `#E5E8EB` | 구분선, 테두리 |
| `--success` | `#1FC48E` | 성공 지표 |

### 2.2 노을테크 디자인 원칙

1. **AI의 신뢰성** — 파란색(Primary Blue)으로 정확성·신뢰감 표현
2. **따뜻한 기술** — 노을 오렌지(Accent)로 차가운 AI에 인간적 따뜻함 추가
3. **B2B 명확성** — 명확한 수치, 단계별 설명으로 구매 의사결정 지원
4. **한국어 가독성** — Pretendard 폰트, 충분한 줄간격(1.6)

### 2.3 섹션별 디자인 전략

| 섹션 | 배경 | 목적 |
|------|------|------|
| Hero | Dark (#202632) + Blue gradient | 강렬한 첫인상, 신뢰감 |
| Social Proof | White | 숫자 중심, 깔끔하게 |
| Features | Light Gray (#F9FAFB) | 카드 3개, 차별점 강조 |
| How It Works | White | 3단계 프로세스 명확화 |
| Pricing | Light Gray (#F9FAFB) | 요금제 비교 카드 |
| Company | Dark (#202632) | 브랜드 신뢰 강화 |
| Careers | Blue (#EBF3FF) | 채용 어필 |
| Footer | Dark (#191F28) | 정보 정리 |

---

## 3. 디자인 토큰 (CSS Custom Properties)

```css
:root {
  /* Brand Colors */
  --primary: #0064FF;
  --primary-hover: #0050D0;
  --primary-light: #EBF3FF;
  --accent: #FF6B35;
  --dark: #202632;

  /* Text */
  --text-primary: #191F28;
  --text-secondary: #6B7684;
  --text-tertiary: #9EA7AD;
  --text-inverse: #FFFFFF;

  /* Background */
  --bg-base: #FFFFFF;
  --bg-subtle: #F9FAFB;
  --bg-muted: #F2F4F6;
  --bg-dark: #202632;
  --bg-darker: #191F28;

  /* Border */
  --border-default: #E5E8EB;
  --border-strong: #C8CDD2;

  /* Status */
  --success: #1FC48E;
  --warning: #FF6B00;
  --error: #FF4D4F;

  /* Spacing */
  --space-4: 4px;
  --space-8: 8px;
  --space-12: 12px;
  --space-16: 16px;
  --space-20: 20px;
  --space-24: 24px;
  --space-32: 32px;
  --space-48: 48px;
  --space-64: 64px;
  --space-96: 96px;

  /* Border Radius */
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --radius-xl: 20px;
  --radius-2xl: 28px;
  --radius-full: 9999px;

  /* Shadow */
  --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.06);
  --shadow-md: 0 8px 24px rgba(0, 0, 0, 0.10);
  --shadow-lg: 0 16px 40px rgba(0, 0, 0, 0.14);
  --shadow-blue: 0 8px 24px rgba(0, 100, 255, 0.30);

  /* Typography */
  --font-family: 'Pretendard', -apple-system, BlinkMacSystemFont,
                 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif;
  --font-display: 800;
  --font-bold: 700;
  --font-semibold: 600;
  --font-regular: 400;

  /* Transition */
  --transition-fast: 200ms cubic-bezier(0.4, 0, 0.2, 1);
  --transition-normal: 300ms cubic-bezier(0.4, 0, 0.2, 1);
  --transition-slow: 500ms cubic-bezier(0.4, 0, 0.2, 1);

  /* Layout */
  --container-max: 1200px;
  --container-pad-desktop: 80px;
  --container-pad-mobile: 20px;
  --nav-height: 64px;
}
```

---

## 4. 참고 자료 (Sources)

- [Toss Design System — 토스 기술 블로그](https://toss.tech/article/toss-design-system)
- [디자인 시스템 다시 생각해보기 — Toss.tech](https://toss.tech/article/rethinking-design-system)
- [토스 브랜드 리소스 센터](https://brand.toss.im/)
- [Toss Design System (TDS) — 앱인토스 개발자센터](https://developers-apps-in-toss.toss.im/design/components.html)
- [디자이너 3명의 관점으로 본 토스의 사용자 경험](https://brunch.co.kr/@wepostit/3)
- [토스 디자인 시스템 Archives — 토스피드](https://blog.toss.im/tag/토스-디자인-시스템/)
- [Toss Brand Resources — brand.toss.im](https://brand.toss.im/)
