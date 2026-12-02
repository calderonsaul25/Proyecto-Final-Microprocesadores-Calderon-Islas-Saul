#include <stdint.h>
extern void __main(void);
void Reset_Handler(void){__main();}
void Default_Handler(void){for(;;){}}
/* Reset clock HSI 8 MHz; no interrupts enabled. */
__attribute__((section("RESET"),used)) const uintptr_t vectors[16]={0x20005000u,(uintptr_t)Reset_Handler,(uintptr_t)Default_Handler,(uintptr_t)Default_Handler,(uintptr_t)Default_Handler,(uintptr_t)Default_Handler,(uintptr_t)Default_Handler,0,0,0,0,(uintptr_t)Default_Handler,(uintptr_t)Default_Handler,0,(uintptr_t)Default_Handler,(uintptr_t)Default_Handler};
