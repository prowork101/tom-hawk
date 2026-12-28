#include "report.hpp"
namespace demo {
std::size_t count_reviewed(const std::vector<Document>& records) noexcept { std::size_t count=0; for (const auto& row: records) if (row.reviewed) ++count; return count; }
}
