#include <iostream>
#include <fstream>
#include <vector>
#include "json.hpp"  // nlohmann/json 라이브러리
#include <Eigen/Dense>  // Eigen 라이브러리

using json = nlohmann::json;
using namespace std;
using namespace Eigen;

int main() {
    // JSON 파일 열기
    ifstream file("sindy_coefficients.json");
    json j;
    file >> j;

    // JSON에서 coefficients 데이터 가져오기
    vector<vector<double>> coeff_data = j["coefficients"].get<vector<vector<double>>>();

    // 행렬 크기 계산
    int rows = coeff_data.size();
    int cols = coeff_data[0].size();

    // Eigen 행렬 생성
    MatrixXd coefficients(rows, cols);

    // 데이터를 Eigen 행렬에 복사
    for (int i = 0; i < rows; ++i) {
        for (int j = 0; j < cols; ++j) {
            coefficients(i, j) = coeff_data[i][j];
        }
    }

    // 출력
    cout << "Eigen Matrix:" << endl;
    cout << coefficients << endl;

    return 0;
}
