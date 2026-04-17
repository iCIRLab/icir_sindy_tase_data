rostopic echo -b data.bag -p /ns1/real_robot/object_parameter > object_parameter.csv 
rostopic echo -b data.bag -p /ns1/real_robot/object_velocity > object_velocity.csv
rostopic echo -b data.bag -p /ns1/real_robot/object_acceleration > object_acceleration.csv  

rostopic echo -b data.bag -p /ns1/real_robot/joint_states > joint_states.csv  
rostopic echo -b data.bag -p /ns1/real_robot/joint_set > joint_set.csv  

rostopic echo -b data.bag -p /ns1/real_robot/Fext_local_forObjectEstimation > Fext_local_forObjectEstimation.csv
rostopic echo -b data.bag -p /ns1/real_robot/Fext_local > Fext_local.csv
rostopic echo -b data.bag -p /ns1/real_robot/Fext_global > Fext_global.csv
rostopic echo -b data.bag -p /ns1/real_robot/Finput_local > Finput_local.csv

rostopic echo -b data.bag -p /ns1/real_robot/velocity_offset > velocity_offset.csv      
rostopic echo -b data.bag -p /ns1/real_robot/robot_g_local > robot_g_local.csv

#rostopic echo -b data.bag -p /ns1/robotiq_ft_sensor > robotiq_ft_sensor.csv

rostopic echo -b data.bag -p /ns1/real_robot/eigenvalues > eigenvalues.csv                                                            
