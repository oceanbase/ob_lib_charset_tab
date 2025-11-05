#ifndef OB_CTYPE_UCA_TAB_H_
#define OB_CTYPE_UCA_TAB_H_

#include "ob_ctype_tab.h"
#include "str_uca_type.h"


extern ObUCAInfo ob_uca_v400;
extern ObUCAInfo ob_uca_v520;
extern unsigned char ob_uca520_length[4352];
extern uint16 *ob_uca520_weight[4352];
extern unsigned char ob_uca_length[256];
extern uint16 *ob_uca_weight[256];

#endif  // OB_CTYPE_UCA_TAB_H_