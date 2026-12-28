find_package(GTest CONFIG REQUIRED)
include(GoogleTest)
add_executable(demo_tests unit/test_report.cpp)
target_link_libraries(demo_tests PRIVATE demo_report GTest::gtest_main)
tomahawk_docs_warnings(demo_tests)
gtest_discover_tests(demo_tests)
find_package(Python3 REQUIRED COMPONENTS Interpreter)
add_test(NAME report_output COMMAND "${Python3_EXECUTABLE}"
  "${CMAKE_CURRENT_SOURCE_DIR}/integration/test_output.py" "$<TARGET_FILE:tomahawk_docs>")
add_test(NAME package_helpers COMMAND "${Python3_EXECUTABLE}"
  "${CMAKE_CURRENT_SOURCE_DIR}/integration/test_helpers.py")
