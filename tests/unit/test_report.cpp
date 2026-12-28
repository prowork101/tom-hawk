#include "report.hpp"
#include <gtest/gtest.h>
TEST(Demo, SampleAndEmpty) {
    EXPECT_EQ(demo::count_reviewed({}),0u); EXPECT_EQ(demo::count_reviewed({{"a",true},{"b",false},{"c",true}}),2u);
}
