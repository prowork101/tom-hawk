#pragma once
#include <cstddef>
#include <string_view>
#include <vector>
namespace demo {
struct Document { std::string_view title; bool reviewed; };
std::size_t count_reviewed(const std::vector<Document>& records) noexcept;
}
