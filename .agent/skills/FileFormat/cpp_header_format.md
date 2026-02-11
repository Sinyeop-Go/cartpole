```markdown
---
name: cpp-header-format
description: Defines the standard file structure for Robotics C++ header files (.hpp).
---

# Robotics C++ Header File Format

When generating `.hpp` files for Robotics/ROS2/Control contexts, follow this modern C++ structure.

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

#pragma once

// 1. Standard Includes
#include <vector>
#include <memory>
#include <string>

// 2. Third-party Includes
// #include <Eigen/Core>

// 3. Project Includes
#include "common/types.hpp"

namespace ${project_namespace} {
namespace ${module_namespace} {

/**
 * @brief ${ClassName} class for robotic control.
 * Detailed description of the class responsibility.
 */
class ${ClassName} {
public:
    // ======================================================================
    // Public Constants & Types
    // ======================================================================
    static constexpr double kDefaultFrequency = 100.0;

    // ======================================================================
    // Constructors & Destructors
    // ======================================================================
    explicit ${ClassName}(const std::string& name);
    virtual ~${ClassName}() = default;

    // Delete copy constructor/assignment if unique ownership is required
    ${ClassName}(const ${ClassName}&) = delete;
    ${ClassName}& operator=(const ${ClassName}&) = delete;

    // ======================================================================
    // Public Methods
    // ======================================================================
    /**
     * @brief Updates the control loop.
     * @param dt Time step in seconds.
     */
    void update(double dt);
    
    double getPosition() const;

private:
    // ======================================================================
    // Private Members (Trailing Underscore)
    // ======================================================================
    std::string name_;
    double position_;
    
    // Internal helper method
    void calculateDynamics_();
};

} // namespace ${module_namespace}
} // namespace ${project_namespace}