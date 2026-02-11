---
name: c-source-format
description: Defines the standard file structure for Embedded C source files (.c).
---

# Embedded C Source File Format

When generating `.c` files for Firmware/Embedded contexts, follow this strict structure.

## Structure Template

```c
/**
 * @file ${filename}
 * @author Sinyeop Go (tigergo98@gmail.com)
 * @brief ${brief_description}
 * @version 0.1
 * @date ${YYYY-MM-DD}
 * @copyright Copyright (c) ${YYYY} Sinyeop Go
 */

/*---------------------------------------------------------------------------
    Includes
---------------------------------------------------------------------------*/
#include "${module_name}.h"
#include <stdint.h>
#include <stdbool.h>
// Add other project includes here

/*---------------------------------------------------------------------------
    Defines and Macros
---------------------------------------------------------------------------*/
#define MAX_BUFFER_SIZE     (64U)

/*---------------------------------------------------------------------------
    Typedefs (Private)
---------------------------------------------------------------------------*/
typedef struct {
    uint32_t tick;
    bool is_active;
} internal_state_t;

/*---------------------------------------------------------------------------
    Private Variables (Static)
---------------------------------------------------------------------------*/
static internal_state_t g_state; // Prefix 'g_' for global-scope, even if static

/*---------------------------------------------------------------------------
    Private Function Prototypes (Static)
---------------------------------------------------------------------------*/
static void internal_process(void);
static bool validate_input(uint32_t input);

/*---------------------------------------------------------------------------
    Global Functions (Implementation)
---------------------------------------------------------------------------*/
return_t ${module_name}_init(void) {
    // Implementation
    return RET_OK;
}

/*---------------------------------------------------------------------------
    Private Functions (Implementation)
---------------------------------------------------------------------------*/
static void internal_process(void) {
    // Implementation
}

/** < end of file > */