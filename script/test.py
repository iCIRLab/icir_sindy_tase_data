import numpy as np

np.set_printoptions(linewidth=200)  # 한 줄 최대 길이 설정


# 입력 문자열 리스트 (10개)
str_list = ['1', 'v_wx', 'v_wy', 'v_wz', 'sin(1 a_x)', 'sin(1 a_y)', 'sin(1 a_z)', 
            'sin(1 a_wx)', 'sin(1 a_wy)', 'sin(1 a_wz)']

# 변환 함수 정의
def str_to_numpy_func(expr):
    try:
        if 'sin(' in expr:  # sin(숫자 변수) 형태 확인
            inside = expr[4:-1]  # 'sin(...)' 내부 추출
            parts = inside.split()  # 공백 기준으로 숫자와 변수 분리
            num = float(parts[0])  # 숫자로 변환
            var = parts[1]  # 변수명 (ex: a_x)

            return lambda var_dict: np.sin(num * var_dict[var])
        elif expr.isnumeric():  # 숫자인 경우 float 변환
            return lambda var_dict: np.full(var_dict['v_wx'].shape, float(expr))  # 같은 크기의 배열로 반환
        else:  # 변수인 경우
            return lambda var_dict: var_dict[expr]
    except:
        return lambda var_dict: np.zeros_like(var_dict['v_wx'])  # 변환할 수 없는 경우 0 반환

# 변환된 리스트 생성 (각 요소는 함수)
numpy_funcs = [str_to_numpy_func(s) for s in str_list]

# 예제 입력 변수 (딕셔너리 형태로 전달)
variables = {
    'v_wx': np.array([1.0, 2.0, 3.0]),
    'v_wy': np.array([4.0, 5.0, 6.0]),
    'v_wz': np.array([7.0, 8.0, 9.0]),
    'a_x': np.array([0.1, 0.2, 0.3]),
    'a_y': np.array([0.4, 0.5, 0.6]),
    'a_z': np.array([0.7, 0.8, 0.9]),
    'a_wx': np.array([1.0, 1.1, 1.2]),
    'a_wy': np.array([1.3, 1.4, 1.5]),
    'a_wz': np.array([1.6, 1.7, 1.8])
}

# 계산 수행 (각 열에 대해 NumPy 연산 수행)
results = np.vstack([func(variables) for func in numpy_funcs]).T  # 3x10 행렬

# 출력
print("Result (3x10 Matrix):")
print(results)
print(results.size)
