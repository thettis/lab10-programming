// СР 3: средний балл каждого студента из CSV.

#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>

int main() {
    std::ifstream file("grades.csv");
    if (!file.is_open()) {
        std::cout << "Файл не найден\n";
        return 1;
    }

    std::map<std::string, int> totals;
    std::map<std::string, int> counts;

    std::string line;
    std::getline(file, line);  // заголовок
    while (std::getline(file, line)) {
        std::stringstream ss(line);
        std::string name, subject, grade;
        std::getline(ss, name, ',');
        std::getline(ss, subject, ',');
        std::getline(ss, grade, ',');
        totals[name] += std::stoi(grade);
        counts[name]++;
    }

    for (const auto& pair : totals) {
        double avg = (double)pair.second / counts[pair.first];
        std::cout << pair.first << " : " << avg << "\n";
    }
    return 0;
}
