---
name: c-header-format
description: Defines the standard file structure for Embedded C header files (.h).
---

# Embedded C Header File Format

When generating `.h` files for Firmware/Embedded contexts, follow this strict structure based on the team's convention.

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

#ifndef ${PROJECT}_${MODULE}_${FILENAME}_H_
#define ${PROJECT}_${MODULE}_${FILENAME}_H_

/*---------------------------------------------------------------------------
    Includes
---------------------------------------------------------------------------*/
#include <stdint.h>
#include <stdbool.h>
#include "common/types.h"

/*---------------------------------------------------------------------------
    Defines and Types
---------------------------------------------------------------------------*/
#define MAX_SENSORS     (4U)
#define DEFAULT_GAIN    (1.5f)

/**
 * @brief Module configuration structure
 */
typedef struct {
    uint32_t frequency;
    float gain;
} ${module_name}_cfg_t;

/**
 * @brief Module handle structure
 */
typedef struct {
    bool is_initialized;
    uint32_t state;
} ${module_name}_hdl_t;

/*---------------------------------------------------------------------------
    Macro
---------------------------------------------------------------------------*/
#define IS_VALID_ID(x)  ((x) < MAX_SENSORS)

/*---------------------------------------------------------------------------
    Global variables (external)
---------------------------------------------------------------------------*/
extern uint32_t g_system_tick;

/*---------------------------------------------------------------------------
    Global Functions
---------------------------------------------------------------------------*/
/**
 * @brief Initializes the module.
 * @param[in] cfg Pointer to configuration struct.
 * @param[out] hdl Pointer to handle struct.
 * @return 0 on success, error code otherwise.
 */
extern int32_t ${module_name}_init(const ${module_name}_cfg_t *cfg, ${module_name}_hdl_t *hdl);

extern void ${module_name}_process(${module_name}_hdl_t *hdl);

#endif /* ${PROJECT}_${MODULE}_${FILENAME}_H_ */
/** < end of file > */