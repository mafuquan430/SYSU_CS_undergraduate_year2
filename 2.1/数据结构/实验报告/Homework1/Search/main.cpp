#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <list>
#include <string>
#include <limits>
#include "Search.h"

using namespace std;

int main() {
    cout << "欢迎使用SYSU_Search" << endl;
    cout << "请输入要搜索的文件名（无需.txt）" << endl;

    string filePath, fileName;
    ifstream fileStream;

    while (1) {
         cin >> fileName;
         filePath = "C:\\Users\\86157\\Desktop\\Search\\souce_file\\" + fileName + ".txt";
         fileStream.open(filePath);

         if (!fileStream.is_open()) {
             cout << "该文件不存在，请重试。" << endl; 
         }
		 else break; 
         } 

    // 文件读入并处理
    stringstream contentBuffer;
    contentBuffer << fileStream.rdbuf();
    fileStream.close();
    string fileContent = contentBuffer.str();
    string processedContent;
    int periodFlag = 0;
    for (char c : fileContent) {
        if (c == '.') {
            processedContent += c;
            periodFlag = 1;
            continue;
        }
        if (periodFlag) {
            processedContent += '\n';
            processedContent += c;
            periodFlag = 0;
        } else {
            processedContent += c;
        }
    }

    // 写到新文件
    ofstream output("C:\\Users\\86157\\Desktop\\Search\\processed_file\\processed_" + fileName + ".txt");
    if (output.is_open()) {
        output << processedContent;
        output.close();
        cout << "文件已处理。" << endl;
    } else {
        cout << "文件处理失败。" << endl;
    }

    SYSU_hash hashSearch(100);
    int searchAgain = 1;

    while (searchAgain) {
        string keyword;
        cout << "请输入要搜索的单词：" << endl;
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
        getline(cin, keyword);

        string processedFile = "C:\\Users\\86157\\Desktop\\Search\\processed_file\\processed_" + fileName + ".txt";
        ifstream processedStream(processedFile);
        ifstream processedStreamCopy(processedFile);//复制一个文件流用于显示结果
        hashSearch.performSearch(keyword, processedStream);
        hashSearch.displayResults(keyword, processedStreamCopy);
        
        // 二次搜索
        cout << "选择"<<endl<<"按1:继续搜索"<<endl<<"按0:退出程序" << endl;
        cin >> searchAgain;
        processedStream.close();
    }
    return 0;
}

