# LangGraph Harness

LangGraph, LangChain, Deep Agents 작업을 공식 문서 기준으로 조사하고, 올바른 추상화를 고르고, 비권장 패턴을 리뷰하기 위한 Codex 플러그인 저장소입니다.

이 저장소는 다음을 제공합니다.

- `langgraph-docs` 스킬을 통한 공식 문서 조사
- `create_agent`, `StateGraph`, `create_deep_agent` 중 적절한 방향 선택
- deprecated API 또는 비공식 패턴 리뷰
- 공식 소스 목록, 패턴 규칙, 템플릿 문서
- `hitl`, `memory`, `skills`, `streaming`, `tools`, `middleware`, 예제 문서까지 포함한 topic 기반 조사
- LangChain multi-agent의 `handoffs`, `skills`, `router`, `subagents`, tutorial 예제까지 포함한 조사

## 저장소 구조

- `.agents/plugins/marketplace.json`: repo-local marketplace entry
- `plugins/langchain-harness/`: 실제 설치되는 Codex plugin bundle
- `plugins/langchain-harness/docs/`: 공식 소스 목록, 패턴 규칙, 템플릿
- `plugins/langchain-harness/skills/`: docs, scaffold, review, refresh 스킬
- `plugins/langchain-harness/scripts/validate_harness.py`: 구조 검증 스크립트

## templates가 관리하는 항목

`plugins/langchain-harness/docs/templates/` 아래 템플릿은 스킬들이 결과를 어떤 형식으로 정리해야 하는지에 대한 출력 규격입니다. 설정 파일이 아니라 결과 문서의 기본 틀을 관리합니다.

- `research-brief.md`
  - `langgraph-docs` 가 공식 문서 조사 결과를 정리할 때 쓰는 형식입니다.
  - 관리 항목:
    - 질문
    - 사용한 공식 소스
    - 핵심 발견 사항
    - 버전 재확인 내용
    - 추천 방향
    - 남은 리스크
- `implementation-brief.md`
  - `langgraph-scaffold` 가 구현 방향을 잡을 때 쓰는 형식입니다.
  - 관리 항목:
    - 구현 목표
    - 선택한 추상화 (`create_agent`, `StateGraph`, `create_deep_agent`)
    - 필수 공식 패턴
    - 피해야 할 패턴
    - 제안 구현 구조
    - 근거가 된 공식 소스
- `review-findings.md`
  - `langgraph-review` 가 코드 리뷰 결과를 정리할 때 쓰는 형식입니다.
  - 관리 항목:
    - 전체 요약
    - 파일/라인 단위 이슈
    - 위반한 규칙
    - 권장 교체 패턴
    - 근거 공식 소스
    - 이슈가 없을 때의 결과 형식

즉, templates는 "무엇을 조사할지"를 관리하는 게 아니라 "조사/설계/리뷰 결과를 어떤 항목으로 정리할지"를 관리합니다.

## 설치

1. 이 저장소를 clone 합니다.
2. Codex 에서 repo-local marketplace 파일인 `.agents/plugins/marketplace.json` 을 노출합니다.
3. local marketplace 에서 `langchain-harness` 플러그인을 설치합니다.

## 사용 흐름

### 1. 공식 문서 조사

현재 기준의 LangGraph/LangChain/Deep Agents 동작을 먼저 확인하고 싶을 때 사용합니다.

예시:

```text
langgraph-docs를 사용해서 현재 LangGraph v1 기준으로 interrupt와 Command(resume=...) 패턴을 공식 문서로 찾아서 요약해줘.
```

```text
langgraph-docs를 사용해서 create_agent와 StateGraph를 언제 나눠 써야 하는지 공식 문서 기준으로 정리해줘.
```

아래처럼 기능 주제만 던져도 되도록 설계했습니다.

```text
langgraph-docs를 사용해서 hitl, memory, streaming을 각각 공식 문서 기준으로 정리해줘.
```

```text
langgraph-docs를 사용해서 tools, middleware, ToolRuntime 사용법과 공식 예시를 찾아서 요약해줘.
```

```text
langgraph-docs를 사용해서 built-in middleware 종류와 각각 언제 쓰는지 공식 문서 기준으로 정리해줘.
```

```text
langgraph-docs를 사용해서 SummarizationMiddleware, HumanInTheLoopMiddleware, ToolRetryMiddleware 같은 built-in middleware 예시를 찾아서 설명해줘.
```

```text
langgraph-docs를 사용해서 Deep Agents skills와 실제 예시 문서를 찾아서 설명해줘.
```

```text
langgraph-docs를 사용해서 LangChain multi-agent의 handoffs, skills, router, subagents를 각각 공식 문서 기준으로 정리해줘.
```

### 2. 구현 방향 결정

요구사항을 어떤 추상화로 구현해야 할지 헷갈릴 때 사용합니다.

예시:

```text
langgraph-scaffold를 사용해서 이 요구사항이 create_agent, StateGraph, create_deep_agent 중 어디에 맞는지 공식 문서 근거와 함께 정리해줘.
```

```text
사용자 승인 단계와 durable execution이 필요한 워크플로우를 만들고 싶어. langgraph-scaffold로 맞는 구조를 잡아줘.
```

### 3. 코드 리뷰

이미 작성한 코드가 공식 패턴을 따르는지 점검할 때 사용합니다.

예시:

```text
langgraph-review로 이 코드가 deprecated API를 쓰는지, checkpoint/thread_id 처리가 빠졌는지 봐줘.
```

```text
이 agent 코드가 manual message merge나 create_react_agent 같은 비권장 패턴을 쓰는지 공식 문서 기준으로 리뷰해줘.
```

## Multi-Agent / 여러 질문 처리

이 플러그인은 다음 상황에서 질문을 나눠서 공식 문서를 찾도록 설계되어 있습니다.

- multi-agent 구조를 설계할 때
- supervisor / subagent / handoff / task delegation 비교가 필요할 때
- 한 번에 여러 독립 질문이 들어왔을 때
- 여러 아키텍처를 비교해야 할 때

예시:

```text
아래 3가지를 각각 공식 문서 기준으로 조사한 뒤 마지막에 비교해줘.
1. LangChain multi-agent supervisor 패턴
2. Deep Agents subagents 패턴
3. StateGraph로 직접 오케스트레이션하는 방식
```

```text
LangChain multi-agent 문서 기준으로 아래를 각각 찾아서 비교해줘.
1. handoffs
2. skills
3. router
4. subagents
5. custom workflow
그리고 각 패턴의 공식 예제 문서도 같이 보여줘.
```

```text
아래 질문들을 한꺼번에 답하지 말고 각각 공식 문서를 찾아서 정리한 뒤 마지막에 종합 결론을 줘.
1. create_agent에 custom state를 어떻게 넣는가?
2. interrupt 후 resume는 어떻게 하는가?
3. multi-agent로 나눌 기준은 무엇인가?
```

```text
아래 주제들을 각각 공식 문서에서 찾아서 정리해줘.
1. hitl
2. memory
3. skills
4. streaming
5. tools
6. middleware
그리고 마지막에 어떤 상황에서 무엇을 선택해야 하는지 실제 사용 예시 기준으로 요약해줘.
```

## 추천 프롬프트

```text
langgraph-docs를 먼저 사용해서 현재 공식 문서를 조사하고, 그 결과를 바탕으로 구현 방향을 정리해줘.
```

```text
여러 질문이 있으니 질문별로 공식 문서를 따로 조사한 뒤, 마지막에 통합해서 답해줘.
```

```text
multi-agent 구조를 검토해야 하니 supervisor, subagent, deep research 관련 공식 문서를 먼저 찾고 비교해줘.
```

## 검증

아래 명령으로 구조 검증을 실행할 수 있습니다.

```bash
python3 plugins/langchain-harness/scripts/validate_harness.py
```
