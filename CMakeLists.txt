# The following lines of boilerplate have to be in your project's
# CMakeLists in this exact order for cmake to work correctly
cmake_minimum_required(VERSION 3.10)
set(CMAKE_CXX_STANDARD 17)
include($ENV{IDF_PATH}/tools/cmake/project.cmake)
set(EXTRA_COMPONENT_DIRS components)
project(uCosmos_demo)
#set(PROJECT_VER "0.0.1") # this is set in file version.txt

# This is to avoid converting warning into error for LVGL because default setting is too pedantic
idf_build_set_property(COMPILE_OPTIONS "-Wno-error=format=" APPEND)
idf_build_set_property(CXX_COMPILE_OPTIONS "-Wno-deprecated-enum-enum-conversion" APPEND)
idf_build_set_property(CXX_COMPILE_OPTIONS "-Wno-volatile" APPEND)
idf_build_set_property(CXX_COMPILE_OPTIONS "--no-data-sections" APPEND)
