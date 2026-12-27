#**************************************************************************

#**************************************************************************

#import all the necessary libraries from main file
from Main_file import *

#Initializing empty lists to store data extracted from each field individually
field_1 = []
field_2 = []
field_3 = []
field_4 = []
field_5 = []
field_6 = []
field_7 = []
field_8 = []
date_Data = []
time_Data = []

#For loop to store 100 data entries into individual empty lists
for i in range(100):
    field_data_1 = feeds[i]['field1']
    field_1.append(field_data_1)

    field_data_2 = feeds[i]['field2']
    field_2.append(field_data_2)

    field_data_3 = feeds[i]['field3']
    field_3.append(field_data_3)

    field_data_4 = feeds[i]['field4']
    field_4.append(field_data_4)

    field_data_5 = feeds[i]['field5']
    field_5.append(field_data_5)

    field_data_6 = feeds[i]['field6']
    field_6.append(field_data_6)

    field_data_7 = feeds[i]['field7']
    field_7.append(field_data_7)

    date = feeds[i]['created_at']
    date_Data.append(date)

    time_data = date_Data[i][11:]
    time_Data.append(time_data)

#Creating a function to print the stored data in the lists
fields = [field_1, field_2, field_3, field_4, field_5, field_6, field_7, date_Data, time_Data]

def display_field_data(name):
    for i in range(8):
        print("Data from field", i + 1, ':', name[i])


#Calling the function to display the stored data
display_field_data(fields)

#Conversion of data to float and removing none values
def float_coversion(data):
    return [float(a) for a in data if a is not None]


#Calculation of mean values of the first three fields
field_1a = float_coversion(field_1)
mean_field1 = mean(field_1a) if field_1a else float('nan')
print('Mean value of field1 is', mean_field1)

field_2a = float_coversion(field_2)
mean_field2 = mean(field_2a) if field_2a else float('nan')
print('Mean value of field2 is', mean_field2)

field_3a = float_coversion(field_3)
mean_field3 = mean(field_3a) if field_3a else float('nan')
print('Mean value of field3 is', mean_field3)

#Plotting the first three fields from the public thingspeak channel with PM measurements
x_values_field_1 = range(len(field_1a))
x_values_field_2 = range(len(field_2a))
x_values_field_3 = range(len(field_3a))

plt.subplot(3,1,1)
plt.plot(x_values_field_1, field_1a, 'rd-')
plt.axhline(y=mean_field1, color='r', linestyle='--')
plt.xlabel('Sample')
plt.ylabel('ATM')
plt.title('PM 1.0(ATM)')


plt.subplot(3,1,2)
plt.plot(x_values_field_2, field_2a, 'ko-')
plt.axhline(y=mean_field2, color='black', linestyle='--')
plt.xlabel('Sample')
plt.ylabel('ATM')
plt.title('PM 2.5(ATM)')

plt.subplot(3,1,3)
plt.plot(x_values_field_3, field_3a, 'bo-')
plt.axhline(y=mean_field3, color='b', linestyle='--')
plt.xlabel('Sample')
plt.ylabel('ATM')
plt.title('PM 10(ATM)')

plt.tight_layout()
plt.show()