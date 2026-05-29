# HR-AI Practice Project Rules

## Scope

이 프로젝트는 HRD와 AI를 결합한 실습 전용 작업 공간입니다. 채용·평가·급여 등 HR
업무를 AI 도구(챗봇, 프롬프트, 스크립트)로 실습하고 그 결과물을 정리합니다.
문서·트렌드 리서치는 `..\expert 매력일자리\`에서 다루고, 여기서는 손을 움직이는
실습과 코드·분석 산출물을 다룹니다.

## Standalone Rules

- 이 폴더만 단독으로 열어 작업하더라도 이 문서의 안전 경계와 저장 규칙을 따릅니다.
- 실습에 쓰는 데이터는 합성(가짜) 샘플을 원칙으로 합니다.
- 확인되지 않은 수치, 정책, 채용/평가 기준을 사실처럼 작성하지 않습니다.
- 공통 양식이 필요하면 `D:\AgenticWorkspace\templates\`를 참고합니다.

## Data Boundary

- 개인정보, 신청자의 원본 증빙, 비공개 평가 자료, 인증 정보는 `local-only\`에만 둡니다.
- 민감한 원본 자료를 외부 검색이나 외부 모델 입력으로 전달하지 않습니다.
- 외부 모델로 데이터를 보내야 할 경우, 상위의 `shared\sanitized-input\` →
  `shared\model-handoffs\` 경로와 Ollama 로컬 전처리 규칙을 따릅니다.

## Working Locations

- `실습자료\`: 실습 커리큘럼(가이드·프롬프트·샘플)
- `evaluation-report\`: 실습으로 생성한 분석 결과물
- `local-only\`: 동기화하거나 공유하지 않는 민감 원본 자료
