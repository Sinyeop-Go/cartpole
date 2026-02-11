---
description: Executes a project following the V-Model with CI/CD automation (Requirements -> Architecture -> CI/CD -> Implementation -> Verification).
---

# V-Model Project Workflow (with CI/CD)

This workflow guides you through the entire software development lifecycle based on the **V-Model**.
It ensures that every implementation step is paired with an automated verification step via **CI/CD**.



[Image of v-model]


## Phase 1: Requirements & Analysis (Left Top)
> **Goal:** Define WHAT we are building.

1.  **Analyze Request**:
    * Read the user's prompt or specific specification file (e.g., `docs/specs.md`).
    * **Decision Point**: Determine the Tech Stack.
        * **Embedded (C)**: If hardware control, drivers, or firmware.
        * **Robotics (C++)**: If algorithms, ROS2, or high-level control.
2.  **Create Requirement Doc**:
    * If no spec exists, create `docs/requirements.md`.
    * List functional requirements (e.g., "Motor must spin at 100Hz loop", "Planner generates cubic spline").

## Phase 2: System Architecture & Infrastructure (Left Middle)
> **Goal:** Define HOW we will build it and SETUP the automation.

1.  **Define Modules**:
    * Break down the system into logical modules (e.g., `motor_driver`, `pid_controller`).
2.  **Directory Setup**:
    * Create standard folder structure: `src/`, `include/`, `tests/`, `docs/`, `.github/workflows/`.
3.  **Interface Design (Header First)**:
    * **Do not implement logic yet.**
    * Create Header files (`.h` or `.hpp`) first to define APIs.

### Phase 2-B: CI/CD Pipeline Setup
> **Goal:** Automate Build & Test.

1.  **Generate CI Configuration**:
    * Create `.github/workflows/ci.yml` based on the stack.

    * **Scenario A: Embedded (C/Makefile)**
      * **Job**: Install `build-essential`, `cpputest`, `cppcheck`.
      * **Steps**: `make clean`, `make all`, `make test`.
      * **Static Analysis**: Run `cppcheck --enable=all src/`.

    * **Scenario B: Robotics (C++/CMake)**
      * **Job**: Install `cmake`, `libgtest-dev`.
      * **Steps**: `cmake -S . -B build`, `cmake --build build`, `ctest --test-dir build`.
      * **Static Analysis**: Run `clang-tidy` if available.

## Phase 3: Implementation (Bottom of V)
> **Goal:** Write the actual code and Unit Tests simultaneously.

1.  **Module Implementation**:
    * For each module defined in Phase 2, execute the **`generate_module` skill**.
    * **Action**: Generate Source Code (`.c` / `.cpp`).
    * **Action**: Generate Unit Test Code (`tests/test_*.cpp`).
    * **Action**: Generate/Update Build Config (`Makefile` or `CMakeLists.txt`).

## Phase 4: Unit Testing & Local Verification (Right Middle)
> **Goal:** Verify locally before pushing to CI.

1.  **Run Tests Locally**:
    * **Embedded**: Run `make -C tests` (execute CppUTest).
    * **Robotics**: Run `ctest` or `./build/tests/run_tests` (execute GoogleTest).
2.  **Fix & Refine**:
    * If tests fail, analyze the error -> Fix Source Code -> Re-run Tests.
    * **Constraint Check**: Ensure no `malloc` (in C) or `raw pointer` (in C++) violations.

## Phase 5: Integration & Final Validation (Right Top)
> **Goal:** Integrate modules and verify system behavior.

1.  **Develop Main Entry**:
    * Create `src/main.c` (or `.cpp`).
    * Initialize all modules and implement the sequence control loop.
2.  **Code Review**:
    * Execute the **`code-review` skill** on the entire `src/` directory.
    * Check against **Safety Rules** (Math safety, Timeouts).
3.  **CI/CD Simulation**:
    * Ensure `ci.yml` is valid and explain to the user how to interpret CI results (e.g., "Green Checkmark on GitHub").

---

## 🚀 Execution Example

**User Input:**
> "/v-model-lifecycle I want to make a simple drone flight controller with PID."

**Agent Action Sequence:**
1.  **Phase 1**: Creates `docs/requirements.md`. Identifies stack: **Embedded C**.
2.  **Phase 2**: Creates `include/imu.h`, `include/pid.h`.
    * **Phase 2-B**: Creates `.github/workflows/ci.yml` containing `apt-get install cpputest` and `make test`.
3.  **Phase 3**:
    * Generates `src/pid.c` & `tests/test_pid.cpp` (CppUTest).
4.  **Phase 4**: Runs `make test`. All tests pass.
5.  **Phase 5**: Reviews code. Done.