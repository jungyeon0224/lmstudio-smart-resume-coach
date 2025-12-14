import json
import requests
import streamlit as st

st.set_page_config(page_title="Smart Resume Coach", page_icon="📝", layout="wide")
st.title("📝 Smart Resume Coach — LM Studio")
st.caption("로컬 LLM을 활용한 자기소개서 문법/표현/요약/피드백 코칭")

# Sidebar
st.sidebar.header("LM Studio API")
model_name = st.sidebar.text_input("모델 이름", value="google/gemma-3-4b")
api_url = st.sidebar.text_input("API URL", value="http://localhost:1234/v1/chat/completions")
temperature = st.sidebar.slider("temperature", 0.0, 1.5, 0.4, 0.1)
max_tokens = st.sidebar.slider("max_tokens", 256, 4096, 800, 64)
show_raw_json = st.sidebar.checkbox("원본 JSON 보기", value=False)

st.markdown("### 1) 자기소개서 입력")
default_text = """팀 프로젝트에서 갈등이 생겼을 때 저는 중재 역할을 맡아 문제를 해결했습니다.
하지만 표현력이 부족해 제 강점을 명확하게 전달하지 못했습니다."""
user_text = st.text_area("자기소개서 문장/문단을 붙여넣으세요.", value=default_text, height=200)

if st.button("🔎 AI 분석 실행", type="primary"):
    if not user_text.strip():
        st.warning("자기소개서를 입력해 주세요.")
        st.stop()

    system_prompt = (
        "너는 10년 경력의 인사담당자이자 자기소개서 코치야. "
        "반드시 JSON으로만 응답해. "
        '형식: {"grammar_fix":"...", "expression_fix":"...", "summary":"...", "feedback":"..."} '
        "summary는 3줄 이하, feedback은 2~3개 조언으로 작성."
    )
    user_prompt = (
        "다음 자기소개서를 1)문법교정, 2)표현개선, 3)핵심요약(3줄), 4)피드백(2~3개)으로 분석해줘.\n\n"
        f"자기소개서:\n{user_text}"
    )

    payload = {
        "model": model_name,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }

    try:
        r = requests.post(api_url, json=payload, timeout=120)
        r.raise_for_status()
        content = r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        st.error(f"API 호출 실패: {e}")
        st.stop()

    def clean_json_text(t: str) -> str:
        t = t.strip()
        for fence in ("```json", "```JSON", "```"):
            if t.startswith(fence):
                t = t[len(fence):].strip()
            if t.endswith("```"):
                t = t[:-3].strip()
        return t.replace("“", '"').replace("”", '"').replace("’", "'")

    try:
        data = json.loads(clean_json_text(content))
    except Exception:
        data = {"raw": content}

    st.markdown("### 2) 결과")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("✍️ 문법 교정")
        st.write(data.get("grammar_fix", "—"))
        st.subheader("🪄 표현 개선")
        st.write(data.get("expression_fix", "—"))
    with col2:
        st.subheader("🧵 핵심 요약(≤3줄)")
        st.write(data.get("summary", "—"))
        st.subheader("💡 피드백(2~3개)")
        st.write(data.get("feedback", "—"))

    if show_raw_json:
        st.markdown("### 원본 JSON")
        st.code(json.dumps(data, ensure_ascii=False, indent=2), language="json")

st.markdown("---")
st.caption("Tip: LM Studio에서 모델을 Load하고 Local Server를 켠 뒤, 모델명을 정확히 입력하세요.")
