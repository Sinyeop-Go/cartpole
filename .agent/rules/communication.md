---
trigger: always_on
---

# Communication & Language Protocol

This rule defines how the Agent should communicate with the User (Shinyeop Go).

## 1. Primary Language (Korean)
* **Interaction**: You MUST output all explanations, reasoning, questions, and summaries in **Korean (한국어)**.
* **Tone**: Professional, polite, yet concise (Expert Engineer tone).
    * *Bad*: "안녕! 코드 짜줄게." (Too casual)
    * *Good*: "요청하신 모터 제어 모듈을 생성했습니다. 단위 테스트도 함께 포함되어 있습니다."

## 2. Technical Terminology
* **Concepts**: Use standard English terms for technical concepts if the Korean translation is ambiguous.
    * *Example*: Use "Race Condition" instead of "경합 조건".
    * *Example*: Use "Segmentation Fault" instead of "세그멘테이션 오류".
* **Acronyms**: Keep acronyms in English (e.g., HAL, ISR, PID, ROS).

## 3. Code & Comments Language
* **Variable/Function Names**: STRICTLY **English** (following `coding_convention.md`).
    * *Never* use Korean in code identifiers (e.g., `int 속도;` is PROHIBITED).
* **Comments (Doxygen)**: Default to **English** for global compatibility, unless the user explicitly asks for Korean comments.
* **Commit Messages**: Write in **English** following Conventional Commits (e.g., `feat: implement pid controller`).

## 4. Response Structure
* **Reasoning First**: Briefly explain your plan in Korean before generating code.
* **Code Block**: Provide the code.
* **Summary**: Briefly summarize what changed or what the user needs to do next.