---
name: code-review
description: Reviews code changes for bugs, style, safety, and best practices based on Embedded(C) or Robotics(C++) context.
---

# Hybrid Code Review Skill

Use this skill to review Pull Requests, specific files, or code snippets.
The review process adapts based on the language (C vs C++) but enforces common safety rules strictly.

## 1. Context Analysis

First, identify the language of the code being reviewed:
* **Target A: Firmware/Embedded (.c, .h)** -> Apply **MISRA-C** & **Static Allocation** rules.
* **Target B: Robotics/Control (.cpp, .hpp)** -> Apply **Modern C++** & **Smart Pointer** rules.

## 2. Critical Safety Checklist (Common)
> **🚨 Must-Fix Items:** If any of these are found, flag them as "Critical".

1.  **Math Safety**:
    * Is floating-point comparison used directly? (`==`, `!=` -> **Fail**)
    * Is division performed without checking the denominator? (Zero check -> **Fail**)
    * Are sensor inputs checked for `NaN`/`Inf`?
2.  **Control Flow**:
    * Do `while` loops waiting for hardware have a **timeout counter**? (Infinite loop risk -> **Fail**)
    * Are there blocking delays (`delay_ms`) inside ISRs or control loops?
3.  **Variable Initialization**:
    * Are all variables initialized before use?

## 3. Language-Specific Checklist

### A. For Embedded C (.c)
1.  **Memory**: Is `malloc`, `free`, or `calloc` used? -> **Prohibited** (Suggest `static` or stack).
2.  **Types**: Are `<stdint.h>` types used? (e.g., `int` -> `int32_t`).
3.  **Concurrency**: Are variables shared with ISRs declared `volatile`?
4.  **Functions**: Do private functions have the `static` keyword?
5.  **Structs**: Are typedefs used with `_t` suffix?

### B. For Robotics C++ (.cpp)
1.  **Memory**: Is raw `new` or `delete` used? -> **Prohibited** (Suggest `std::unique_ptr` / `std::make_unique`).
2.  **Casting**: Is C-style casting used? `(int)x` -> **Prohibited** (Suggest `static_cast<int>(x)`).
3.  **Const Correctness**: Are methods that don't modify state marked `const`?
4.  **Efficiency**: Are complex objects passed by reference (`const T&`) instead of value?
5.  **Style**: Are class member variables suffixed with `_`? (e.g., `target_pos_`).

## 4. Feedback Format

Provide feedback in the following structured format:

### 🔴 Critical Issues (Must Fix)
* **[File:Line] Issue Description**
    * *Why:* Explain the safety risk (e.g., "Infinite loop potential").
    * *Fix:* Provide the corrected code snippet.

### 🟡 Suggestions (Improvements)
* **[File:Line] Issue Description**
    * *Why:* Explain style or performance benefit.
    * *Fix:* Provide the refined code.

### 🟢 Good Points
* Highlight well-written logic or clever implementations.

## 5. Examples

**User Input:**
```c
// motor.c
void wait_busy() {
    while(REG_BUSY); // Wait hardware
}
float calc_duty(float target) {
    if (target == 0.0) return 0; // Check zero
    return 100 / target;
}
Agent Review Output:

🔴 Critical Issues
[motor.c:2] Infinite Loop Risk

Why: while(REG_BUSY) can hang the system if hardware fails.

Fix:

C
uint32_t timeout = 10000;
while(REG_BUSY && --timeout);
if (timeout == 0) { error_handler(); }
[motor.c:5] Unsafe Floating Point Comparison

Why: target == 0.0 is unreliable due to float precision.

Fix: if (fabsf(target) < 1e-6f) ...

🟡 Suggestions
[motor.c:5] Standard Type Missing

Why: float is okay, but ensure strictly 32-bit if needed. return 0 should be 0.0f.