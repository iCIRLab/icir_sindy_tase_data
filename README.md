# icir_sindy_tase_data
icir sindy alrogirhm with TASE2025 data

## 1. Prerequisites
https://pypi.org/project/pysindy/
```bash
pip install pysindy==1.7.5 #1.7.5 version for ROS noetic
pip install sympy
```

## 2. Run
```bash
pip install sympy
```
### 2.1 run SINDy 
```bash
python3 main1_SINDy_identification.py
```

### 2.2 compare SINDy results w/ measurement data
```bash
python3 main2_data_comparison.py
```

### 2.3 LSM results for object parameters
```bash
python3 main3_LSM.py
```
