---
trigger: always_on
---

# Hybrid Development Constraints (Embedded & Robotics)

## 1. Language Standards
* **Firmware (Drivers, HAL, ISR):** Use **C17/18** (GNU17).
* **Control Logic & Robotics (Algorithm, Planner):** Use **C++17** (GNU++17).
    * *Reason:* Enables modern math libraries, templates, and strict type safety.

## 2. Hardware Abstraction (HAL) & Portability
> **Goal:** Separation of Control Logic from Hardware specifics.

### 2.1 For C Project (Firmware)
* **Port Directory:** Hardware-dependent code MUST be separated in the `port/` directory.
* **Abstract Modules:** Create abstract module functions (e.g., `pwm_set_duty`, `spi_transmit`).
    * Define function prototypes in headers.
    * Implement strictly within `port/` using vendor SDKs.

### 2.2 For C++ Project (Robotics/Control)
* **Interface Classes:** Use **Pure Virtual Classes** (Interfaces) for hardware interaction.
    * *Example:* `class IMotorDriver { virtual void setTorque(float nm) = 0; };`
* **Simulation Support:** The code must be capable of running in a simulation environment (PC/Linux) by swapping the implementation class (e.g., `MockMotorDriver` vs `RealMotorDriver`).

## 3. TI SysConfig & SDK Rules (Strict Hardware)
> **Context:** TI C2000 / MCU Development

1.  **No Guessing (SysConfig):**
    * **Do NOT** guess device names, pinmux, or address definitions.
    * **Source of Truth:** Use macros generated in `ti_drivers_config.h` or `system_defines.h`.
    * *Instruction:* If you need a specific handle (e.g., `myEPWM1_BASE`), ask the user to provide the variable name defined in SysConfig.
2.  **SDK API Usage:**
    * Use strict definitions from provided headers in `refs/drivers/`.
    * Do not invent API names.

## 4. Main Loop & Execution Context
1.  **Template Usage:**
    * Follow the structure of `main.c` provided in `refs/example`.
2.  **SysConfig Initialization:**
    * Assume `Board_init()`, `SysCtl_init()`, and Pinmux setup are handled by SysConfig-generated code unless specified otherwise.
    * Do NOT manually implement pinmux logic.

## 5. Safety Constraints (Critical)
* **Real-time Constraint:** Blocking delays (`delay_ms`) are **PROHIBITED** inside control loops or ISRs. Use non-blocking state machines.
* **Math Safety:**
    * All sensor inputs (ADC, Encoder) must be checked for `NaN` or Out-of-Range before use in Control Algorithms (PID, LQR).
    * Outputs to actuators (PWM, DAC) must be clamped (Saturated) to safe limits.