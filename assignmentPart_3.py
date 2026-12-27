#**************************************************************************

#**************************************************************************

#import all the necessary libraries and data from main and assignment part 1
from Main_file import *
from assignmentPart_1 import *
import time

#Channel id of my thingspeak channel
channel_id = 2635833
write_key = 'DJDHMZ93FH278RN1'
channel = thingspeak.Channel(id=channel_id, api_key=write_key)


#AQI value calculation for PM 2.5
def calculate_pm2_5_aqi(concentration):
    aqi_value = 0
    if 0 <= concentration <= 12.0:
        aqi_value = (((50-0) * (concentration - 0)) / (12 - 0)) + 0
    elif 12.1 <= concentration <= 35.4:
        aqi_value = (((100-51) * (concentration - 12.1)) / (35.4 - 12.1)) + 51
    elif 35.5 <= concentration <= 55.4:
        aqi_value = (((150-101) * (concentration - 35.5)) / (55.5 - 35.5)) + 101
    elif 55.5 <= concentration <= 150.4:
        aqi_value = (((200-151) * (concentration - 55.5)) / (150.4 - 55.5)) + 151
    elif 150.5 <= concentration <= 250.4:
        aqi_value = (((300-201) * (concentration - 150.5)) / (250.4 - 150.5)) + 201
    elif 250.5 <= concentration <= 350.4:
        aqi_value = (((400-301) * (concentration - 250.5)) / (350.4 - 250.5)) + 301
    elif 350.5 <= concentration <= 500.4:
        aqi_value = (((500-401) * (concentration - 350.5)) / (500.4 - 350.5)) + 401
    aqi_value = "{:.4f}".format(aqi_value)
    return aqi_value


#AQI value calculation for PM 10
def calculate_pm10_aqi(concentration):
    aqi_value = 0
    if 0 <= concentration <= 54.0:
        aqi_value = (((50-0) * (concentration - 0)) / (54 - 0)) + 0
    elif 55 <= concentration <= 154:
        aqi_value = (((100-51) * (concentration - 55)) / (154 - 55)) + 51
    elif 155 <= concentration <= 254:
        aqi_value = (((150-101) * (concentration - 155)) / (254 - 155)) + 101
    elif 255 <= concentration <= 354:
        aqi_value = (((200-151) * (concentration - 255)) / (354 - 255)) + 151
    elif 355 <= concentration <= 424:
        aqi_value = (((300-201) * (concentration - 355)) / (424 - 355)) + 201
    elif 425 <= concentration <= 504:
        aqi_value = (((400-301) * (concentration - 425)) / (504 - 425)) + 301
    elif 505 <= concentration <= 604:
        aqi_value = (((500-401) * (concentration - 505)) / (604 - 505)) + 401
    aqi_value = "{:.4f}".format(aqi_value)
    return aqi_value


#List to store AQI values
aqi_pm2_5 = []
aqi_pm10 = []

for aqi_value in field_2a:
    v = calculate_pm2_5_aqi(round(aqi_value, 1))
    aqi_pm2_5.append(v)

for aqi_value in field_3a:
    v = calculate_pm10_aqi(round(aqi_value, 1))
    aqi_pm10.append(v)

print("AQI values for PM2.5:", aqi_pm2_5)
print("AQI values for PM10:", aqi_pm10)
print("channel data is being updated")

#list to store maximum AQI
max_AQI_value = []

#Checking AQI value greater between PM2.5 and PM10
for i in range(len(field_2a)):
    if aqi_pm2_5[i] < aqi_pm10[i]:  # If PM2.5 AQI is less than PM10 AQI
        AQI_maximum = aqi_pm10[i]  # Assign the PM10 AQI value to v
        max_AQI_value.append(AQI_maximum)  # Append the PM10 AQI to the Maximum_AQI list
    else:  # If PM10 AQI is less than PM2.5 AQI
        AQI_maximum = aqi_pm2_5[i]  # Assign the PM2.5 AQI value to v
        max_AQI_value.append(AQI_maximum)  # Append the PM2.5 AQI to the Maximum_AQI list

    channel.update({'field1': aqi_pm2_5[i], 'field2': aqi_pm10[i], 'field3': max_AQI_value[i]})

    time.sleep(0.30)