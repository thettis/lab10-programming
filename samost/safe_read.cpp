// СР 7: безопасное чтение файла (try/catch, пустой вектор при ошибке).

#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

std::vector<std::string> safeRead(const std::string& filename) {
    std::vector<std::string> lines;
    std::ifstream file;
    try {
        file.exceptions(std::ifstream::failbit | std::ifstream::badbit);
        file.open(filename);
        std::string line;
        while (std::getline(file, line)) {
            lines.push_back(line);
        }
    } catch (const std::exception&) {
        if (!file.eof()) {
            std::cout << "Не удалось прочитать файл: " << filename << "\n";
            return {};
        }
    }
    return lines;
}

int main() {
    std::vector<std::string> lines = safeRead("../app.log");
    std::cout << "Строк прочитано: " << lines.size() << "\n";
    std::vector<std::string> empty = safeRead("no_file.txt");
    std::cout << "Строк прочитано: " << empty.size() << "\n";
    return 0;
}
