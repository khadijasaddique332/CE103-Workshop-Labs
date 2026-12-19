clc; clear; close all;

months = {'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'};
consumption = [320, 280, 350, 400, 450, 500];

bar(1:6, consumption);
xticks(1:6);
xticklabels(months);

title('Monthly Electricity Consumption');
xlabel('Month');
ylabel('Consumption (kWh)');
legend('Consumption (kWh)');
grid on;