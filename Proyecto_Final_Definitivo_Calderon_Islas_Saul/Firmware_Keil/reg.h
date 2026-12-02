#ifndef REG_H
#define REG_H
#include <stdint.h>
#define R(a) (*(volatile uint32_t *)(a))
#define RCC 0x40021000u
#define GPIOA 0x40010800u
#define ADC 0x40012400u
#define DMA 0x40020000u
#define UART 0x40013800u
#endif
