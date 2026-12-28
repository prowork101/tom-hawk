#include "report.hpp"
#include <iostream>
int main() {
    const std::vector<demo::Document> records{{"example A",true},{"example B",false},{"example C",true}}; std::cout << "Reviewed documents: " << demo::count_reviewed(records) << "/" << records.size() << "\n";
}
