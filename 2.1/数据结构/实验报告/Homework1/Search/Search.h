#ifndef SEARCH_H
#define SEARCH_H
#include <iostream>
#include <sstream>
#include <string>
#include <fstream>
#include <vector>
#include <list>

class SYSU_hash {
public:
    SYSU_hash(int size = 10) : hashTable(size) {}

    int computeHash(const std::string& searchTerm);

    std::vector<std::string>& retrieveSentences(const std::string& searchTerm);

    void performSearch(std::string searchTerm, std::ifstream& inputFile);

    void displayResults(std::string searchTerm, std::ifstream& inputFile);

    static std::string toLowerCase(const std::string& str);

    void visualize(const std::string &sentence, const std::string &keyword);

private:
    std::vector<std::list<std::pair<std::string, std::vector<std::string>>>> hashTable;
};

#endif

