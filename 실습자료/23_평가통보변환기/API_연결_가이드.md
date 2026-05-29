# Claude API 브라우저 직접 연결 가이드

## ⚠️ 중요한 보안 경고

API 키를 브라우저에서 직접 사용하면 **API 키가 노출됩니다.**
- 다른 사람이 개발자도구로 키를 훔쳐서 사용 가능
- 청구액 폭탄 위험

**이 방식이 적합한 경우:**
- 본인만 쓰는 로컬 도구
- 사내 폐쇄망 + 본인 키
- 학습 목적 단기 실험

**부적합한 경우:**
- 외부 배포 (웹사이트·공개 URL)
- 여러 사람 사용
- 회사 공식 도구

## 방법 1 · fetch() 직접 호출

### 기본 코드
```html
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>평가 통보 변환기</title>
</head>
<body>

<textarea id="input" placeholder="거친 멘트 + 점수 입력"></textarea>
<button onclick="변환하기()">포멀하게 변환</button>
<div id="output"></div>

<script>
const API_KEY = 'sk-ant-...'; // ⚠️ 절대 공개 X

async function 변환하기() {
  const 입력 = document.getElementById('input').value;
  
  const response = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': API_KEY,
      'anthropic-version': '2023-06-01',
      'anthropic-dangerous-direct-browser-access': 'true' // 브라우저 직접 호출 허용
    },
    body: JSON.stringify({
      model: 'claude-sonnet-4-5',
      max_tokens: 1024,
      messages: [{
        role: 'user',
        content: `다음 거친 평가 멘트를 포멀한 인사평가 통보문으로 변환해주세요.\n\n${입력}`
      }]
    })
  });
  
  const data = await response.json();
  document.getElementById('output').innerText = data.content[0].text;
}
</script>

</body>
</html>
```

## 방법 2 · Anthropic SDK 사용

### 설치
```html
<script type="module">
import Anthropic from 'https://cdn.skypack.dev/@anthropic-ai/sdk';

const client = new Anthropic({
  apiKey: 'sk-ant-...',
  dangerouslyAllowBrowser: true // ⚠️ 브라우저 직접 호출 허용
});

const message = await client.messages.create({
  model: 'claude-sonnet-4-5',
  max_tokens: 1024,
  messages: [{
    role: 'user',
    content: '변환할 내용'
  }]
});

console.log(message.content[0].text);
</script>
```

## 헤더 설명

| 헤더 | 값 | 용도 |
|------|----|------|
| Content-Type | application/json | 요청 본문 형식 |
| x-api-key | sk-ant-... | 인증 키 |
| anthropic-version | 2023-06-01 | API 버전 |
| anthropic-dangerous-direct-browser-access | true | 브라우저 직접 호출 명시적 허용 |

## 외부 배포 시 — 백엔드 프록시 권장

### 옵션 A · Cloudflare Workers
```javascript
// worker.js
export default {
  async fetch(request, env) {
    const userInput = await request.text();
    
    const response = await fetch('https://api.anthropic.com/v1/messages', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'x-api-key': env.ANTHROPIC_API_KEY, // 환경 변수
        'anthropic-version': '2023-06-01'
      },
      body: JSON.stringify({
        model: 'claude-sonnet-4-5',
        max_tokens: 1024,
        messages: [{ role: 'user', content: userInput }]
      })
    });
    
    return response;
  }
};
```

브라우저에서는 Worker URL만 호출 → API 키 노출 X.

### 옵션 B · Vercel Functions

```javascript
// api/transform.js
export default async function handler(req, res) {
  const response = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': process.env.ANTHROPIC_API_KEY,
      'anthropic-version': '2023-06-01'
    },
    body: JSON.stringify(req.body)
  });
  
  const data = await response.json();
  res.json(data);
}
```

### 옵션 C · Supabase Edge Functions
```typescript
// supabase/functions/transform/index.ts
Deno.serve(async (req) => {
  const apiKey = Deno.env.get('ANTHROPIC_API_KEY');
  const body = await req.json();
  
  const response = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': apiKey,
      'anthropic-version': '2023-06-01'
    },
    body: JSON.stringify(body)
  });
  
  return new Response(await response.text());
});
```

## 비용 관리

### 토큰 사용량 모니터링
```javascript
console.log('Input tokens:', data.usage.input_tokens);
console.log('Output tokens:', data.usage.output_tokens);
```

### Rate Limit
- 기본 제한 — 분당·시간당 토큰·요청 수
- Pro 계정 — 더 높은 한도
- Anthropic 대시보드에서 사용량 확인

## 학습 효과

1. AI API 직접 호출 이해
2. 브라우저 vs 백엔드 보안 차이
3. API 키 관리 베스트 프랙티스
4. 프로덕션 배포 시 프록시 패턴
