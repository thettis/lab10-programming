// Задание 3 (вариант 3): список покупок — общая стоимость и позиции дороже 1000.

#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

struct Purchase {
    std::string name;
    double price;
    int quantity;
};

std::vector<Purchase> loadPurchases(const std::string& path) {
    std::vector<Purchase> purchases;
    std::ifstream file(path);
    if (!file.is_open()) {
        throw std::runtime_error("файл не найден: " + path);
    }

    std::string line;
    std::getline(file, line);  // пропускаем заголовок "Товар,Цена,Количество"
    while (std::getline(file, line)) {
        if (line.empty()) continue;
        std::stringstream ss(line);
        Purchase p;
        std::string priceStr, quantityStr;
        std::getline(ss, p.name, ',');
        std::getline(ss, priceStr, ',');
        std::getline(ss, quantityStr, ',');
        try {
            p.price = std::stod(priceStr);
            p.quantity = std::stoi(quantityStr);
        } catch (const std::exception&) {
            std::cerr << "Предупреждение: пропущена строка: " << line << "\n";
            continue;
        }
        purchases.push_back(p);
    }
    return purchases;
}

int main() {
    const double threshold = 1000.0;
    try {
        std::vector<Purchase> purchases = loadPurchases("purchases.csv");

        std::cout << "Покупки:\n";
        double total = 0.0;
        for (const auto& p : purchases) {
            double cost = p.price * p.quantity;
            total += cost;
            std::cout << "  " << p.name << " " << std::fixed << std::setprecision(2)
                      << p.price << " x " << p.quantity << " = " << cost << "\n";
        }

        std::cout << "\nОбщая стоимость: " << std::fixed << std::setprecision(2)
                  << total << " руб.\n";
        std::cout << "\nПокупки дороже " << static_cast<int>(threshold) << " руб.:\n";
        for (const auto& p : purchases) {
            double cost = p.price * p.quantity;
            if (cost > threshold) {
                std::cout << "  " << p.name << " " << std::fixed
                          << std::setprecision(2) << cost << " руб.\n";
            }
        }
    } catch (const std::exception& e) {
        std::cout << "Ошибка: " << e.what() << "\n";
    }
    return 0;
}
