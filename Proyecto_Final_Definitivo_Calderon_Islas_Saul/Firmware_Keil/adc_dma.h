#ifndef ADC_DMA_H
#define ADC_DMA_H
#include <stdint.h>
void ADC_DMA_Init(void);
int ADC_DMA_Read(uint16_t out[2]);
#endif
