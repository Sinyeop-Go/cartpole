---
trigger: always_on
---

Hybrid C/C++ Coding Convention (Embedded & Robotics)
Goal: Ensure safety for Firmware (C) while enabling flexibility for Robotics Control (C++). Context:

If file extension is .c or .h: Apply Section A (Strict Embedded C).

If file extension is .cpp or .hpp: Apply Section B (Modern Robotics C++).

Section C (Common Safety) applies to BOTH.

A. Strict Embedded C Rules (Target: .c, .h)
Based on: MISRA-C & Internal IRC Project Standards. Scope: Firmware, Drivers, HAL, RTOS Tasks.

A.1 Naming & Organization
Files: snake_case (e.g., gate_driver.c).

Functions: snake_case (e.g., irc_init(), gd_enable()).

Private: Must use static keyword. Prefix with module name (e.g., static void irc_internal_calc()).

Variables: snake_case.

Globals: Minimize use. Prefix with g_ (e.g., g_system_tick).

Types:

Structs: typedef struct { ... } name_t; (Suffix _t is mandatory).

Enums: typedef enum { ... } name_e; (Suffix _e is mandatory).

Macros: UPPER_SNAKE_CASE (e.g., MAX_CURRENT_LIMIT).

A.2 Memory & Data Types
Strict Types: Use <stdint.h> (uint8_t, int32_t) and <stdbool.h>.

Prohibited Types: Plain int, short, char (except for strings).

Memory:

NO malloc, free, calloc.

All memory must be statically allocated or stack-allocated (watch stack depth).

Pointers: Explicitly use const for read-only pointer arguments.

void process_data(const cfg_t *cfg);

B. Modern Robotics C++ Rules (Target: .cpp, .hpp)
Based on: C++14/17 Standard & ROS2 Style. Scope: Control Algorithms, Path Planning, Simulation, High-level Logic.

B.1 Naming & Organization
Files: snake_case (e.g., trajectory_planner.cpp).

Classes: PascalCase (e.g., MotionController).

Do NOT use typedef struct for classes.

Functions/Methods: snake_case (e.g., compute_dynamics()).

Variables:

Local: snake_case.

Member Variables: snake_case_ (Trailing underscore is MANDATORY to distinguish from locals).

Example: double target_velocity_;

Constants: Use constexpr instead of #define.

constexpr double kMaxVelocity = 5.0; (kPascalCase).

B.2 Memory & Features
Smart Pointers:

Use std::unique_ptr for exclusive ownership.

Use std::shared_ptr only when sharing is strictly necessary.

NO raw new/delete.

Containers: Use std::vector, std::array instead of C-arrays.

Casting:

Use static_cast, reinterpret_cast.

Prohibit C-style casting (type)value.

C. Common Safety & Robustness (Applies to ALL)
CRITICAL: These rules must be followed regardless of language.

C.1 Math Safety (FPU Robustness)
Floating Point:

Firmware (C): Use float (32-bit) with f suffix (e.g., 0.0f).

Robotics (C++): Use double (64-bit) for precision, unless hardware constrained.

Comparisons:

NEVER use == or != for floats.

Use Epsilon: if (abs(a - b) < EPSILON)

Division Protection:

Check denominator before division.

Check inputs for NaN or Inf coming from sensors/ROS.

C.2 Control Flow
Loops: All while loops waiting for hardware/flags MUST have a timeout counter.

Switch: Must always include a default case.

Braces: All control structures (if, for, while) must use braces { }, even for single lines.

C.3 Documentation (Doxygen)
Header: @file, @author, @brief required at top of file.

Functions: Public functions must document @param and @return.