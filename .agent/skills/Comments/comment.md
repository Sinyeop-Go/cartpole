---
name: doxygen-comments
description: Generates standardized Doxygen comments for C (Embedded) and C++ (Robotics) code structures.
---

# Doxygen Comment Skill

This skill defines the documentation standards for **Shinyeop Go's projects**.
All comments must be parsable by Doxygen.

## 1. File Header (Universal)
Every file (`.c`, `.h`, `.cpp`, `.hpp`) **MUST** start with this block.

```c
/**
 * @file ${filename}
 * @author Sinyeop Go (tigergo98@gmail.com)
 * @brief ${Brief description of the file's purpose}
 * @version 0.1
 * @date ${YYYY-MM-DD}
 * @copyright Copyright (c) ${YYYY} Sinyeop Go
 */
2. Function & Method Comments
A. General Rules
Location:

Public API: Document in the Header File (.h/.hpp).

Private/Static: Document in the Source File (.c/.cpp).

Tags:

@brief: Short summary (1 sentence).

@param [in]: Input parameters.

@param [out]: Output parameters (pointers/references modified).

@return: Description of return value or enum.

@note (Optional): Implementation details or warnings.

@warning (Optional): Critical safety info (e.g., "Blocks for 10ms").

B. C Style Example (Functions)
C
/**
 * @brief Calculates the motor duty cycle.
 * @param [in] target_vel Target velocity in rpm.
 * @param [in] current_vel Current velocity feedback in rpm.
 * @param [out] duty Pointer to store the calculated duty.
 * @return error_code_e Returns ERR_NONE on success.
 * @warning This function contains floating point division. Check for zero before calling.
 */
extern error_code_e mc_calc_duty(float target_vel, float current_vel, float *duty);
C. C++ Style Example (Class Methods)
C++
/**
 * @brief Updates the trajectory planner.
 * * Uses cubic spline interpolation to generate the path.
 * * @param [in] dt Time step in seconds.
 * @return true If the path is valid.
 * @return false If collision is detected.
 */
bool update(double dt);
3. Data Structures
A. Structs & Enums (C Style)
Use block comments /** ... */ for the type, and member comments.

C
/**
 * @brief Motor configuration structure.
 * @note Must be initialized before calling mc_init().
 */
typedef struct {
    uint32_t id;        /**< CAN ID of the motor */
    float max_current;  /**< Current limit in Amps */
    float kp;           /**< Position gain P */
} motor_cfg_t;

/**
 * @brief System operation states.
 */
typedef enum {
    STATE_IDLE = 0,     /**< System is waiting */
    STATE_RUN,          /**< System is active */
    STATE_FAULT         /**< Error occurred */
} sys_state_e;
B. Classes (C++ Style)
Use block comments for the Class, and ///< for members.

C++
/**
 * @brief PID Controller class with anti-windup.
 * @todo Implement derivative filter.
 */
class PidController {
public:
    /**
     * @brief Computes the control output.
     * @param error The difference between target and current.
     * @return double Control signal (u).
     */
    double compute(double error);

private:
    double kp_;         ///< Proportional gain
    double ki_;         ///< Integral gain
    double integral_;   ///< Accumulated error
};
4. Macros & Global Variables (C Only)
Macros
C
/**
 * @brief Maximum allowed current in Amps.
 * @warning Setting this higher than 20.0f may damage the driver.
 */
#define MAX_CURRENT_LIMIT (15.0f)
Global Variables
Rule: Global variables are discouraged. If used, document heavily.

C
/**
 * @brief System tick counter.
 * @note Incremented every 1ms in the ISR.
 */
extern volatile uint32_t g_sys_tick;
5. Execution Instruction (To Agent)
When generating code:

Always generate the File Header first.

If generating a Header File (.h/.hpp), attach Doxygen comments to Classes, Structs, Enums, and Public Functions.

If generating a Source File (.c/.cpp), attach Doxygen comments to Private/Static Functions.

For C++ members (var_), use the ///< description style for compactness.