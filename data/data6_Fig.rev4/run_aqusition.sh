cd kimm_catkin
source devel/setup.bash

cd ..

#rosbag record /ns1/real_robot/Fext_local_forObjectEstimation /ns1/real_robot/Fext_local /ns1/real_robot/Fext_global /ns1/real_robot/joint_states /ns1/real_robot/joint_set /ns1/real_robot/object_acceleration /ns1/real_robot/object_velocity /ns1/real_robot/object_parameter /ns1/real_robot/Finput_local /ns1/real_robot/velocity_offset /ns1/real_robot/robot_g_local /ns1/robotiq_ft_sensor

rosbag record /ns1/real_robot/Fext_local_forObjectEstimation /ns1/real_robot/Fext_local /ns1/real_robot/Fext_global /ns1/real_robot/joint_states /ns1/real_robot/joint_set /ns1/real_robot/object_acceleration /ns1/real_robot/object_velocity /ns1/real_robot/object_parameter /ns1/real_robot/Finput_local /ns1/real_robot/velocity_offset /ns1/real_robot/robot_g_local /ns1/real_robot/eigenvalues
