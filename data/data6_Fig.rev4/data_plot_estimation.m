clear all
close all
clc

load object_parameter.csv;
load object_velocity.csv;
load object_acceleration.csv;
load joint_states.csv;
load joint_set.csv;
load Fext_local_forObjectEstimation.csv;
load Fext_global.csv;
load eigenvalues.csv;
% load Finput_local.csv;
load robot_g_local.csv;

duration = 10;
dt = 0.001;

start_point = 547;

end_point = start_point + duration / dt;
t = [0:dt:duration];

isplot = 1; %1:plot, 0:no plot

%% object parameter
mass = object_parameter(start_point:end_point,2);
comx = object_parameter(start_point:end_point,3);
comy = object_parameter(start_point:end_point,4);
comz = object_parameter(start_point:end_point,5);

result_mass = mass(end);
result_comx = comx(end);
result_comy = comy(end);
result_comz = comz(end);

results = [result_mass, result_comx, result_comy, result_comz]

%% robot velocity
vx = object_velocity(start_point:end_point,2);
vy = object_velocity(start_point:end_point,3);
vz = object_velocity(start_point:end_point,4);
wx = object_velocity(start_point:end_point,5);
wy = object_velocity(start_point:end_point,6);
wz = object_velocity(start_point:end_point,7);

%% robot acceleration
ax = object_acceleration(start_point:end_point,2);
ay = object_acceleration(start_point:end_point,3);
az = object_acceleration(start_point:end_point,4);
alphax = object_acceleration(start_point:end_point,5);
alphay = object_acceleration(start_point:end_point,6);
alphaz = object_acceleration(start_point:end_point,7);

%% external force in local coordinates
fx = Fext_local_forObjectEstimation(start_point:end_point,2);
fy = Fext_local_forObjectEstimation(start_point:end_point,3);
fz = Fext_local_forObjectEstimation(start_point:end_point,4);
tx = Fext_local_forObjectEstimation(start_point:end_point,5);
ty = Fext_local_forObjectEstimation(start_point:end_point,6);
tz = Fext_local_forObjectEstimation(start_point:end_point,7);

%% g
g1 = robot_g_local(start_point:end_point,3);
g2 = robot_g_local(start_point:end_point,4);
g3 = robot_g_local(start_point:end_point,5);

% figure;
% plot(t,g1,'k')
% hold on
% plot(t,g2,'r')
% plot(t,g3,'b')

%% eigenvalues
eig1 = eigenvalues(start_point:end_point,3);
eig2 = eigenvalues(start_point:end_point,4);
eig3 = eigenvalues(start_point:end_point,5);
eig4 = eigenvalues(start_point:end_point,6);
eig5 = eigenvalues(start_point:end_point,7);
eig6 = eigenvalues(start_point:end_point,8);

%% hand velocity
v1 = -1.5;
Px = -1*[0 0 0; 0 0 -v1; 0 v1 0];

vh = [vx vy vz]' + Px * [wx wy wz]';
vh = vh';

%% plot
if isplot == 1
    %% Fig.4
    figure;
    tiledlayout(4, 2, 'TileSpacing', 'Compact', 'Padding', 'Compact');
    
    nexttile;
    plot(t,mass,'b','LineWidth',2)
    hold on
    plot([0 duration],[1.28 1.28],'--r','LineWidth',2)
    xlabel('(a) mass')
    ylabel('mass (kg)')    
    % grid on
    legend('estimated','effective',"Location","Southeast","NumColumns",2)
    set(gca, 'FontSize', 16)
    axis([0 duration 0.0 2])
    ax = gca;
    ax.LineWidth = 2;
    
    nexttile;
    plot(t,comx,'k','LineWidth',2)
    hold on
    plot(t,comy,'r','LineWidth',2)
    plot(t,comz,'b','LineWidth',2)
    plot([0 duration],[0 0],'--k','LineWidth',2)
    plot([0 duration],[-0.1 -0.1],'--r','LineWidth',2)
    plot([0 duration],[0.15 0.15],'--b','LineWidth',2)
    xlabel('(b) COM')
    ylabel('COM (m)')
    % grid on
    legend('comx','comy','comz','dcomx','dcomy','dcomz',"Location","Southeast","NumColumns",6)
    set(gca, 'FontSize', 16)    
    axis([0 duration -0.5 0.5])
    yticks([-0.5 0 0.5])
    ax = gca;
    ax.LineWidth = 2;
    
    nexttile;    
    plot(t,vx,'k','LineWidth',2)
    hold on
    plot(t,vy,'r','LineWidth',2)
    plot(t,vz,'b','LineWidth',2)
    xlabel('(c) translational roobot mootion')
    ylabel('robot motion (m/sec)')
    % grid on
    legend('vx','vy','vz',"Location","Southeast","NumColumns",3)
    set(gca, 'FontSize', 16)
    axis([0 duration -0.3 0.3])
    yticks([-0.3 0 0.3])
    ax = gca;
    ax.LineWidth = 2;
    
    nexttile;    
    plot(t,wx,'k','LineWidth',2)
    hold on
    plot(t,wy,'r','LineWidth',2)
    plot(t,wz,'b','LineWidth',2)
    xlabel('(d) rotational roobot mootion')
    ylabel('robot motion (rad/sec)')
    % grid on
    legend('vrx','vry','vrz',"Location","Southeast","NumColumns",3)
    set(gca, 'FontSize', 16)
    axis([0 duration -0.5 0.5])
    yticks([-0.5 0 0.5])
    ax = gca;
    ax.LineWidth = 2;
    
    nexttile;
    plot(t,vh(:,1),'k','LineWidth',2)
    hold on
    plot(t,vh(:,2),'r','LineWidth',2)
    plot(t,vh(:,3),'b','LineWidth',2)
    xlabel('(e) translational human mootion')
    ylabel('human motion (m/sec)')
    % grid on
    legend('vx','vy','vz',"Location","Southeast","NumColumns",3)
    set(gca, 'FontSize', 16)
    axis([0 duration -0.3 0.3])
    yticks([-0.3 0 0.3])
    ax = gca;
    ax.LineWidth = 2;
    
    nexttile;
    plot(t,wx,'k','LineWidth',2)
    hold on
    plot(t,wy,'r','LineWidth',2)
    plot(t,wz,'b','LineWidth',2)
    xlabel('(f) rotational human mootion')
    ylabel('human motion (rad/sec)')
    % grid on
    legend('vrx','vry','vrz',"Location","Southeast","NumColumns",3)
    set(gca, 'FontSize', 16)
    axis([0 duration -0.5 0.5])
    yticks([-0.5 0 0.5])
    ax = gca;
    ax.LineWidth = 2;
    
    nexttile;    
    plot(t,fx,'k','LineWidth',2)
    hold on
    plot(t,fy,'r','LineWidth',2)
    plot(t,fz,'b','LineWidth',2)
    xlabel(['(g) translational Fext' newline 't(sec)'])
    ylabel(['calibrataed' newline 'external force (N)'])
    % grid on
    legend('fx','fy','fz',"Location","Southeast","NumColumns",3)
    set(gca, 'FontSize', 16)
    axis([0 duration -20 20])
    yticks([-20.0 0 20.0])
    ax = gca;
    ax.LineWidth = 2;
    
    nexttile;    
    plot(t,tx,'k','LineWidth',2)
    hold on
    plot(t,ty,'r','LineWidth',2)
    plot(t,tz,'b','LineWidth',2)
    xlabel(['(h) rotational Fext' newline 't(sec)'])
    ylabel(['calibrataed' newline 'external torque (Nm)'])
    % grid on
    legend('tx','ty','tz',"Location","NorthEast","NumColumns",3)
    set(gca, 'FontSize', 16)
    axis([0 duration -3 3])
    yticks([-3 0 3])
    % axis([0 20 -5 5])
    % yticks([-5.0 -2.5 0 2.5 5.0])
    ax = gca;
    ax.LineWidth = 2;

%     nexttile;
%     plot([0 duration],[0 0],'--k','LineWidth',2)
%     hold on
%     plot(t,eig1,'b','LineWidth',2)
%     plot(t,eig2,'r','LineWidth',2)
%     plot(t,eig3,'c','LineWidth',2)
%     xlabel('t(sec)')
%     ylabel(['eigenvalues' newline '123'])
%     % grid on
%     legend('eigenvluae 1','eigenvluae 2','eigenvluae 3',"Location","Southeast","NumColumns",3)
%     set(gca, 'FontSize', 16)
%     axis([0 duration -2 5])
%     yticks([-2 0 5])    
%     ax = gca;
%     ax.LineWidth = 2;
% 
%     nexttile;
%     plot([0 duration],[0 0],'--k','LineWidth',2)
%     hold on
%     plot(t,eig4,'b','LineWidth',2)
%     plot(t,eig5,'r','LineWidth',2)
%     plot(t,eig6,'c','LineWidth',2)
%     xlabel('t(sec)')
%     ylabel(['eigenvalues' newline '456'])
%     % grid on
%     legend('eigenvluae 4','eigenvluae 5','eigenvluae 6',"Location","Southeast","NumColumns",3)
%     set(gca, 'FontSize', 16)
%     axis([0 duration -0.1 0.1])
%     yticks([-0.1 0 0.1])    
%     ax = gca;
%     ax.LineWidth = 2;    

    set(gcf,'position',[10,100,2000,1400])    
end

%% save
% t6 = t;
% vh6 = vh;
% w6 = [wx wy wz];
% save("data6.mat", 't6','vh6','w6')