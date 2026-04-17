
# Three-axis force and three-axis torque data obtained from an ATI force-torque sensor.
# The data measured from the sensor includes uncertainty data such as noise, bias, and friction.

import numpy as np
from a_dataload import load_data

def measurement(name):

    start_point, end_point, franka_ft, g, v, a = load_data(name)
    dt = 0.001    

    t = np.linspace(0, (end_point - start_point)*dt, (end_point - start_point))    

    gcsv = np.genfromtxt(g, delimiter=',', skip_header=1)
    vcsv = np.genfromtxt(v, delimiter=',', skip_header=1)
    acsv = np.genfromtxt(a, delimiter=',', skip_header=1)    
    ftc = np.genfromtxt(franka_ft, delimiter=',', skip_header=1)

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
    
    fcx = ftc[start_point:end_point,1]
    fcy = ftc[start_point:end_point,2]
    fcz = ftc[start_point:end_point,3]
    tcx = ftc[start_point:end_point,4]
    tcy = ftc[start_point:end_point,5]    
    tcz = ftc[start_point:end_point,6]    

    data = np.array([ v_x, v_y, v_z, v_wx, v_wy, v_wz, g_x, g_y, g_z, a_x, a_y, a_z, a_wx, a_wy, a_wz, fcx, fcy, fcz, tcx, tcy, tcz])  
    
    return t, data







