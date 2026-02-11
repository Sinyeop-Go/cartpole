---
name: cpp-source-format
description: Defines the standard file structure for Robotics C++ source files (.cpp).
---

# Robotics C++ Source File Format

When generating `.cpp` files for Robotics/ROS2/Control contexts, follow this modern C++ structure.

## Structure Template

```cpp
/**
 * @file ${filename}
 * @author Sinyeop Go (tigergo98@gmail.com)
 * @brief ${brief_description}
 * @version 0.1
 * @date ${YYYY-MM-DD}
 * @copyright Copyright (c) ${YYYY} Sinyeop Go
 */

// 1. Primary Include
#include "${module_name}.hpp"

// 2. Standard Library Includes
#include <cmath>
#include <iostream>
#include <algorithm>

// 3. Third-party Includes (e.g., Eigen, ROS)
// #include <Eigen/Dense>

// 4. Project Includes
#include "utils/math_helpers.hpp"

namespace ${project_namespace} {
namespace ${module_namespace} {

// =========================================================================
// Anonymous Namespace (Private Constants & Helpers)
// =========================================================================
namespace {
    constexpr double kEpsilon = 1e-6;
    
    // Helper function restricted to this file (replaces static functions)
    bool isValid(double value) {
        return std::abs(value) > kEpsilon;
    }
} // namespace

// =========================================================================
// Class Implementation
// =========================================================================
${ClassName}::${ClassName}() 
    : value_(0.0) {
    // Constructor implementation
}

${ClassName}::~${ClassName}() {
    // Destructor implementation
}

void ${ClassName}::update() {
    // Method implementation
    if (isValid(value_)) {
        // logic...
    }
}

} // namespace ${module_namespace}
} // namespace ${project_namespace}