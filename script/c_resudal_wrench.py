
# Unmodeled dynamics identified using SINDy in the offline learning process.

import numpy as np
import json
from a_dataload import load_data
from c_sindy_results import sindy_results

# 변환 함수 정의
# def str_to_numpy_func(expr): #expr=feature_list, var_dict=variables
#     try:
#         if 'sin(' in expr:  # sin(숫자 변수) 형태 확인
#             inside = expr[4:-1]  # 'sin(...)' 내부 추출
#             parts = inside.split()  # 공백 기준으로 숫자와 변수 분리
#             num = float(parts[0])  # 숫자로 변환
#             var = parts[1]  # 변수명 (ex: a_x)

#             return lambda var_dict: np.sin(num * var_dict[var])
#         elif expr.isnumeric():  # 숫자인 경우 float 변환
#             return lambda var_dict: np.full(var_dict['v_wx'].shape, float(expr))  # 같은 크기의 배열로 반환
#         else:  # 변수인 경우
#             return lambda var_dict: var_dict[expr]
#     except:
#         return lambda var_dict: np.zeros_like(var_dict['v_wx'])  # 변환할 수 없는 경우 0 반환
    
#     #개념적으로는 아래와 같음
#     # numpy_funcs = [
#     # lambda var_dict: np.full(var_dict['v_wx'].shape, 1.0),  # '1'
#     # lambda var_dict: var_dict['v_wx'],  # 'v_wx'
#     # lambda var_dict: var_dict['v_wy'],  # 'v_wy'
#     # lambda var_dict: var_dict['v_wz'],  # 'v_wz'
#     # lambda var_dict: np.sin(1 * var_dict['a_x']),  # 'sin(1 a_x)'
#     # lambda var_dict: np.sin(1 * var_dict['a_y']),  # 'sin(1 a_y)'
#     # lambda var_dict: np.sin(1 * var_dict['a_z']),  # 'sin(1 a_z)'
#     # lambda var_dict: np.sin(1 * var_dict['a_wx']),  # 'sin(1 a_wx)'
#     # lambda var_dict: np.sin(1 * var_dict['a_wy']),  # 'sin(1 a_wy)'
#     # lambda var_dict: np.sin(1 * var_dict['a_wz'])   # 'sin(1 a_wz)'
#     # ]

def sindy(name):    

    start_point, end_point, _, g_localPath, objectVelocityPath, objectAccelerationPath = load_data(name)

    dt = 0.001
    t = np.linspace(0, (end_point - start_point)*dt, (end_point - start_point))

    gcsv = np.genfromtxt(g_localPath, delimiter=',',skip_header=1)         
    vcsv = np.genfromtxt(objectVelocityPath, delimiter=',',skip_header=1)    
    acsv = np.genfromtxt(objectAccelerationPath, delimiter=',',skip_header=1) 

    g_x = gcsv[start_point:end_point,2]
    g_y = gcsv[start_point:end_point,3]
    g_z = gcsv[start_point:end_point,4]    

    v_x = vcsv[start_point:end_point,1]
    v_y = vcsv[start_point:end_point,2]
    v_z = vcsv[start_point:end_point,3]
    v_wx = vcsv[start_point:end_point,4]
    v_wy = vcsv[start_point:end_point,5]
    v_wz = vcsv[start_point:end_point,6]

    a_x = acsv[start_point:end_point,1]
    a_y = acsv[start_point:end_point,2]
    a_z = acsv[start_point:end_point,3]
    a_wx = acsv[start_point:end_point,4]
    a_wy = acsv[start_point:end_point,5]
    a_wz = acsv[start_point:end_point,6]    

    # ## main1_SINDy_identification에서 구한 coefficient로 residual_wrench 계산 ##
    # # JSON 데이터에서 변수 추출
    # with open("sindy_coefficients.json", "r") as f:
    #     loaded_data = json.load(f)

    # feature_list = loaded_data["feature_list"]
    # coefficients = np.array(loaded_data["coefficients"])
    # # print(coefficients.shape)    

    # # 변환된 리스트 생성 (각 요소는 함수)
    # numpy_funcs = [str_to_numpy_func(s) for s in feature_list]
    # # print(feature_list)

    # # 예제 입력 변수 (딕셔너리 형태로 전달)
    # variables = {
    #     'v_x': v_x,
    #     'v_y': v_y,
    #     'v_z': v_z,
    #     'v_wx': v_wx,
    #     'v_wy': v_wy,
    #     'v_wz': v_wz,        
    #     "g_x" : g_x,
    #     "g_y" : g_y,
    #     "g_z" : g_z,
    #     'a_x': a_x,
    #     'a_y': a_y,
    #     'a_z': a_z,
    #     'a_wx': a_wx,
    #     'a_wy': a_wy,
    #     'a_wz': a_wz
    # }

    # # 계산 수행 (각 열에 대해 NumPy 연산 수행)
    # #numpy_funcs는 10개있고, 각각에 10001개 입력으로 results 생성
    # results = np.vstack([func(variables) for func in numpy_funcs]).T  
    # featured_data = results.T
    # print(featured_data.shape)

    feature_list, coefficients, featured_data = sindy_results(name)

    residual_wrench = np.matmul(coefficients, featured_data)
    # print(residual_wrench.shape)

    # # optimizer = ps.STLSQ(threshold=0.06)
    # fx = -0.095 *1 + 0.206 *v_wx + 9.407 *v_wy + 3.134 *v_wz + -1.421 *np.sin(1 *a_x) + 0.895 *np.sin(1 *a_y) + -0.434 *np.sin(1 *a_z) + 0.370 *np.sin(1 *a_wx) + -0.242 *np.sin(1 *a_wy) + -0.099 *np.sin(1 *a_wz)
    # fy = 0.465 *1 + 2.281 *v_wx + 13.154 *v_wy + -7.369 *v_wz + -2.044 *np.sin(1 *a_x) + -1.123 *np.sin(1 *a_y) + -1.315 *np.sin(1 *a_z) + 0.626 *np.sin(1 *a_wx) + 0.921 *np.sin(1 *a_wy) + -0.539 *np.sin(1 *a_wz)
    # fz = 0.677 *1 + 0.734 *v_wx + 7.334 *v_wy + -10.422 *v_wz + -0.248 *np.sin(1 *a_y) + -1.555 *np.sin(1 *a_z) + 0.223 *np.sin(1 *a_wx) + -0.214 *np.sin(1 *a_wy) + 0.110 *np.sin(1 *a_wz)
    # tx = 0.115 *v_wx + -2.778 *v_wy + -2.746 *v_wz + -0.520 *np.sin(1 *a_x) + 0.381 *np.sin(1 *a_y) + 0.317 *np.sin(1 *a_wy) + -0.107 *np.sin(1 *a_wz)
    # ty = 0.318 *1 + 0.405 *v_wx + 3.829 *v_wy + -5.679 *v_wz + 0.287 *np.sin(1 *a_y) + 0.161 *np.sin(1 *a_z) + -0.149 *np.sin(1 *a_wy) + 0.162 *np.sin(1 *a_wz)
    # tz = 0.071 *1 + -1.193 *v_wx + -7.586 *v_wy + 2.111 *v_wz + -0.090 *np.sin(1 *a_x) + -0.360 *np.sin(1 *a_y) + 0.126 *np.sin(1 *a_z) + -0.140 *np.sin(1 *a_wx) + -0.115 *np.sin(1 *a_wz)    
    # data = np.array([v_x, v_y, v_z, v_wx, v_wy, v_wz, g_x, g_y, g_z, a_x, a_y, a_z, a_wx, a_wy, a_wz, fx, fy, fz, tx, ty, tz ])                

    data = np.array([v_x, v_y, v_z, v_wx, v_wy, v_wz, g_x, g_y, g_z, a_x, a_y, a_z, a_wx, a_wy, a_wz, residual_wrench[0][:], residual_wrench[1][:], residual_wrench[2][:], residual_wrench[3][:], residual_wrench[4][:], residual_wrench[5][:] ])                
    # print(data.shape)
    return t, data