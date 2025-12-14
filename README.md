# 🧠 Smart Resume Coach (LM Studio 기반 AI 자기소개서 코칭)

2021145050 유정연

## 📌 프로젝트 개요
Smart Resume Coach는 **로컬 LLM 실행 도구인 LM Studio**와  
**Streamlit 웹 UI**를 활용하여 사용자의 자기소개서를 분석하고  
표현 개선, 문장 교정, 요약 피드백을 제공하는 AI 코칭 프로그램입니다.

본 프로젝트는 외부 API를 사용하지 않고,  
**로컬 환경에서 AI 모델을 실행**한다는 점에서 개인정보 보호와 학습 목적에 적합합니다.

---

## 🎯 프로젝트 목표
- AI 코딩 도구(LM Studio)를 활용한 실습형 프로그램 구현
- 프롬프트 설계를 통한 문장 분석 및 피드백 생성
- 자기소개서 작성 능력 향상을 돕는 실용적 AI 서비스 제작

---

프로그램을 통해 얻을 수 있는 점

🔹 ① AI 코딩 도구 활용 경험

LM Studio를 활용하여 로컬 LLM을 실제 서비스 형태로 연동

OpenAI-compatible API 구조 이해

AI 모델을 “이론”이 아닌 “실제 프로그램”으로 활용

🔹 ② 프롬프트 설계 능력 향상

자기소개서 문장을 분석하도록 프롬프트를 설계

단순 질문이 아닌

문맥 분석

표현 평가

개선 제안

요약 결과 생성
과 같은 목적 지향적 프롬프트 구성 경험

🔹 ③ 실용적인 AI 서비스 구현 경험

Streamlit을 활용한 웹 UI 구현

사용자가 직접 문장을 입력하고 결과를 확인하는 인터랙티브 프로그램

취업 준비, 글쓰기 연습 등 실생활 활용 가능

🔹 ④ AI 결과 해석 능력 향상

AI가 제시한 결과를 단순히 받아들이는 것이 아니라
“왜 이렇게 수정되었는지”를 이해하고 판단하는 능력 향상

프로그램 주요 기능 요약

자기소개서 문장 입력

AI 기반 문맥 분석

표현 개선 피드백 제공

핵심 요약 문장 제안

온도(temperature), 토큰 수 등 파라미터 조절 가능

## 🛠 사용 기술
- **Python 3.12**
- **Streamlit** (웹 UI)
- **LM Studio**
- **Local LLM: google/gemma-3-4b**
- OpenAI-compatible API (`/v1/chat/completions`)

---

## ⚙️ 실행 환경
- OS: Windows
- Python: 3.12+
- LM Studio 실행 필수 (Local Server ON)

---

UI 실행화면 

<img width="1213" height="1040" alt="스크린샷 2025-12-14 093115" src="https://github.com/user-attachments/assets/db8a4122-8fae-49fa-a475-4af98706fbff" />
<img width="1212" height="1040" alt="스크린샷 2025-12-14 093134" src="https://github.com/user-attachments/assets/a62aaa3d-ae94-4de2-b3de-7bad0f8e41e4" />


## 🚀 실행 방법

### 1️⃣ LM Studio 실행
- 모델: `google/gemma-3-4b`
- Local Server ON
- API 주소 확인  


### 2️⃣ 패키지 설치
```bash
python -m pip install -r requirements.txt

3️⃣ 앱 실행
python -m streamlit run app.py

4️⃣ 브라우저 접속
http://localhost:8501
