---
name: generate_module
description: Generates C/C++ source, header, AND unit tests with build configs (Makefile/CMake).
---

# Generate Module & Test Skill

Use this skill when the user asks to create a new "module", "class", "driver", or "feature".
This skill enforces the **Implementation + Verification** pair rule.

## 1. Context Analysis & Strategy

Before generating files, determine the **Development Stack**:

| Context | Language | Test Framework | Build System | File Ext |
| :--- | :--- | :--- | :--- | :--- |
| **Embedded (Firmware)** | **C** | **CppUTest** | **Makefile** | `.c`, `.h` |
| **Robotics (Control)** | **C++** | **GoogleTest** | **CMake** | `.cpp`, `.hpp` |

## 2. File Generation Steps

You must generate **4 files** for every request:
1.  **Header File** (`include/` or `src/`)
2.  **Source File** (`src/`)
3.  **Test File** (`tests/`)
4.  **Build Config** (Update `tests/Makefile` or `tests/CMakeLists.txt`)

---

### Step A: Source Code Generation (Review Rules)

Follow `.agent/rules/coding_convention.md` strictly.
- **Header**: Doxygen, Include Guards, Structs/Classes.
- **Source**: Implementation.

---

### Step B: Unit Test Generation

#### **Scenario 1: Embedded C (CppUTest)**
* **File:** `tests/test_${module}.cpp` (CppUTest uses C++ to test C)
* **Template:**
    ```cpp
    #include "CppUTest/TestHarness.h"
    
    extern "C" {
        #include "${module}.h"
    }

    TEST_GROUP(${Module}Group) {
        void setup() {
            ${module}_init();
        }
        void teardown() {
            // cleanup
        }
    };

    TEST(${Module}Group, ShouldInitializeCorrectly) {
        // checks
        LONGS_EQUAL(0, ${module}_get_status());
    }
    ```

#### **Scenario 2: Robotics C++ (GoogleTest)**
* **File:** `tests/test_${module}.cpp`
* **Template:**
    ```cpp
    #include <gtest/gtest.h>
    #include "${module}.hpp"

    class ${ClassName}Test : public ::testing::Test {
    protected:
        void SetUp() override {
            // setup code
        }
        ${ClassName} module_;
    };

    TEST_F(${ClassName}Test, Initialization) {
        EXPECT_EQ(module_.getStatus(), 0);
        EXPECT_TRUE(module_.isReady());
    }
    ```

---

### Step C: Build System Configuration

#### **Scenario 1: Embedded C (Makefile for CppUTest)**
If `tests/Makefile` does not exist, create it. If it exists, append the new object.
* **Template (New Makefile)**:
    ```makefile
    # Set this to your CppUTest installation directory
    CPPUTEST_HOME ?= /usr/local
    
    COMPONENT_NAME = ${Module}_tests
    
    # Source files (User Code)
    SRC_DIRS = ../src
    # Test files
    TEST_SRC_DIRS = .
    
    INCLUDE_DIRS =\
      ../include \
      $(CPPUTEST_HOME)/include
    
    include $(CPPUTEST_HOME)/build/MakefileWorker.mk
    ```

#### **Scenario 2: Robotics C++ (CMake for GoogleTest)**
If `tests/CMakeLists.txt` does not exist, create it. If it exists, append the new test target.
* **Template (Snippet to Append)**:
    ```cmake
    # Add Test Executable for ${Module}
    add_executable(test_${module} test_${module}.cpp)
    target_link_libraries(test_${module} PRIVATE 
        GTest::gtest_main 
        ${ProjectLibraryName} # Link against main project lib
    )
    add_test(NAME ${Module}Test COMMAND test_${module})
    ```

---

## 3. Execution Instruction (To Agent)

1.  **Identify Context**: Is this "Embedded/Driver" (C) or "Robotics/Planner" (C++)?
2.  **Generate Implementation**: Create `.c/.h` or `.cpp/.hpp`.
3.  **Generate Test**: Create the corresponding test file in `tests/`.
4.  **Update Build**:
    - **Embedded**: Check `tests/Makefile`. Ensure the source paths include the new file.
    - **Robotics**: Check `tests/CMakeLists.txt`. Add the `add_executable` and `add_test` lines.
5.  **Output Review**: Verify that headers are included correctly in the test file (e.g., `extern "C"` for CppUTest).

## 4. Examples

**User:** "Create a PID controller for the robot arm."
**Action:**
- **Context:** Robotics (C++) -> GoogleTest.
- **Files:**
  - `src/PidController.cpp`
  - `include/PidController.hpp`
  - `tests/test_pid_controller.cpp` (using `TEST_F`, `EXPECT_NEAR`)
  - Update `tests/CMakeLists.txt` (add test target)

**User:** "Make a SPI driver for the sensor."
**Action:**
- **Context:** Embedded (C) -> CppUTest.
- **Files:**
  - `src/spi_driver.c`
  - `include/spi_driver.h`
  - `tests/test_spi_driver.cpp` (using `TEST_GROUP`, `extern "C"`)
  - Check `tests/Makefile`