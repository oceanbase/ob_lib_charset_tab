# 码表源文件列表（*_tab.cpp）
set(TAB_FILES
    charset/ob_ctype_ascii_tab.cpp
    charset/ob_ctype_big5_tab.cpp
    charset/ob_ctype_cp850_tab.cpp
    charset/ob_ctype_cp932_tab.cpp
    charset/ob_ctype_dec8_tab.cpp
    charset/ob_ctype_eucjpms_tab.cpp
    charset/ob_ctype_euckr_tab.cpp
    charset/ob_ctype_gb18030_tab.cpp
    charset/ob_ctype_gb2312_tab.cpp
    charset/ob_ctype_gbk_tab.cpp
    charset/ob_ctype_hkscs_tab.cpp
    charset/ob_ctype_hkscs31_tab.cpp
    charset/ob_ctype_hp8_tab.cpp
    charset/ob_ctype_latin1_tab.cpp
    charset/ob_ctype_macroman_tab.cpp
    charset/ob_ctype_sjis_tab.cpp
    charset/ob_ctype_swe7_tab.cpp
    charset/ob_ctype_tis620_tab.cpp
    charset/ob_ctype_ujis_tab.cpp
    charset/ob_ctype_utf8_tab.cpp
    charset/ob_ctype_uca_tab.cpp
    charset/uca900_data.cpp
)

# UCA900 码表文件
set(UCA_FILES
    charset/uca900_zh_tbls.cc
    charset/uca900_zh2_tbls.cc
    charset/uca900_zh3_tbls.cc
    charset/uca900_ja_tbls.cc
)

set(ALL_SOURCES ${TAB_FILES} ${UCA_FILES})
add_library(charset_tables STATIC ${ALL_SOURCES})
include_directories(${CMAKE_SOURCE_DIR})
