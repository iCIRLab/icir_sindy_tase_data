
# SINDy unmodeled identification process
import numpy as np
import pysindy as ps
import json
from b_measured_wrench import measurement
from b_expected_wrench import expected

name = 'train'

t, mdata = measurement(name)
_, expdata = expected(name, 'obj')  # 데이터 #물체종류 #lpf
residual = mdata - expdata

X = np.stack((mdata[0], mdata[1], mdata[2], mdata[3], mdata[4], mdata[5]), axis=-1)
U = np.stack((mdata[6], mdata[7], mdata[8], mdata[9], mdata[10], mdata[11], mdata[12], mdata[13], mdata[14]), axis=-1)
DX = np.stack((residual[15], residual[16], residual[17], residual[18], residual[19], residual[20]), axis=-1)

inputs_temp = np.tile([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14], 2)
inputs_per_library = np.reshape(inputs_temp, (2, 15))

for i in range(9): #1차
    inputs_per_library[0, 6 + i] = 3
for i in range(3):
    inputs_per_library[0, i] = 3
for i in range(9): #1차
    inputs_per_library[1, i] = 14
# print(inputs_per_library)

poly_1st_library = ps.PolynomialLibrary(degree=1, include_bias=True)
# poly_2nd_library = ps.PolynomialLibrary(degree=2, include_bias=True)
fourier_library = ps.FourierLibrary(include_cos=False)

generalized_library = ps.GeneralizedLibrary([poly_1st_library, fourier_library], inputs_per_library = inputs_per_library)
# optimizer = ps.STLSQ(threshold=0.35) #best
optimizer = ps.STLSQ(threshold=0.35)

model = ps.SINDy(
    feature_library=generalized_library,
    optimizer=optimizer,
    feature_names=["v_x", "v_y", "v_z", "v_wx", "v_wy", "v_wz", "g_x", "g_y", "g_z", "a_x", "a_y", "a_z", "a_wx", "a_wy", "a_wz"]
)

model.fit(X, x_dot=DX, u=U, t=t)
model.print()

print(model.score(X, x_dot=DX, u=U, t=t))
# print(model.get_feature_names())
# print(len(model.get_feature_names()))
# print(model.coefficients())
# print(model.equatㅏions())

# JSON으로 저장
json_data = {"feature_list":model.get_feature_names(),
             "coefficients":model.coefficients().tolist()}

with open("sindy_coefficients.json", "w") as f:
    json.dump(json_data, f, indent=2)