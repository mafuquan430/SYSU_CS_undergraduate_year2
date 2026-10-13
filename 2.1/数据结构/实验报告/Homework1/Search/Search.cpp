#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <algorithm>
#include <sstream>
#include <functional>
#include <cctype>
#include "Search.h" 

using namespace std;

// 将字符串转为小写
string SYSU_hash::toLowerCase(const string& str) {
    string lowerStr = str;
    transform(lowerStr.begin(), lowerStr.end(), lowerStr.begin(), ::tolower);
    return lowerStr;
}

// 可视化函数
void SYSU_hash::visualize(const string &sentence, const string &keyword)
{
    string lowerSentence = toLowerCase(sentence);
    string lowerKeyword = toLowerCase(keyword);

    size_t pos = 0;
    string marker(sentence.size(), ' ');

    while ((pos = lowerSentence.find(lowerKeyword, pos)) != string::npos) {
        fill(marker.begin() + pos, marker.begin() + pos + keyword.size(), '*');
        pos += keyword.size(); 
    }
    cout << marker << endl;
}

// 搜索并将结果存入哈希表
void SYSU_hash::performSearch(string searchTerm, ifstream& inputFile) {
    int position = computeHash(searchTerm);

    string line;
    while (getline(inputFile, line)) {
        string lowerLine = toLowerCase(line);
        string lowerTerm = toLowerCase(searchTerm);

        if (lowerLine.find(lowerTerm) != string::npos) {
            vector<string>& sentences = retrieveSentences(searchTerm);
            sentences.push_back(line);
        }
    }
}

void SYSU_hash::displayResults(string searchTerm, ifstream& inputFile) {
    vector<string>& sentences = retrieveSentences(searchTerm);
    if (sentences.empty()) {
        cout << "查无结果" << endl;
    } 
    else {
        for (const auto& sentence : sentences) {
            cout << sentence << endl;
            visualize(sentence, searchTerm); // 调用 visualize 函数来可视化
        }
    }
}

// 计算哈希值
int SYSU_hash::computeHash(const string& searchTerm) {
    uint64_t hashValue = 0;
    for (size_t i = 0; i < searchTerm.size(); ++i) {
        hashValue = hashValue * 31 + searchTerm[i];
    }
    return hashValue % hashTable.size();
}

vector<string>& SYSU_hash::retrieveSentences(const string& searchTerm) {
    int position = computeHash(searchTerm); 
    auto& bucket = hashTable[position]; 

    for (auto& entry : bucket) {
        if (entry.first == searchTerm) {
            return entry.second;  
        }
    }
    bucket.push_back({searchTerm, vector<string>()});  
    return bucket.back().second;  
}

