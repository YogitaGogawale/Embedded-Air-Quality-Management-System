#**************************************************************************

#**************************************************************************

#import all the necessary libraries and data from main and assignment part 1
from Main_file import *
from assignmentPart_1 import *
import time

#Conversion of data to float and removing none values
def float_coversion(data):
    return [float(a) for a in data if a is not None]


field_6a = float_coversion(field_6)
field_6_celsius = []

#Conversion of temperature from Fahrenheit to Celsius
for temp_f in field_6a:
    temp_c = (temp_f - 32) * (5 / 9)
    field_6_celsius.append(temp_c)
    temp_f = temp_f + 1
field_6_in_celsius = list(map(float, field_6_celsius))
field_7a = float_coversion(field_7)

#Store values in FIFO deque
field_6_in_celsius = deque(field_6_in_celsius)
field_7a = deque(field_7a)

# initialize GPIO
RPi.setwarnings(False)
RPi.setmode(RPi.BCM)
RPi.cleanup()


while True:
    #for i in range(100):
        print(i)
        #read data using pin 4
        sensor_data = dht11.DHT11(pin=4)
        dht11_result = sensor_data.read()
        #read until valid values
        while not dht11_result.is_valid():
            dht11_result = sensor_data.read()

        #Displaying temperature and humidity
        print("Temperature: %-3.1f C" % dht11_result.temperature)
        print("Humidity: %-3.1f %%" % dht11_result.humidity)
        temperature = dht11_result.temperature
        humidity = dht11_result.humidity
        #updating FIFO buffer with new temperature and humidity readings
        if len(field_6_in_celsius) > 100:
            field_6_in_celsius.popleft()
            field_6_in_celsius.append(temperature)
        if len(field_7a) > 100:
            field_7a.popleft()
            field_7a.append(humidity)

        time.sleep(10)
        #time.sleep(1)

        #calculation of average temperature and humidity
        avg_temp_in_celsius = mean(field_6_in_celsius)
        print(f"mean temperature: {avg_temp_in_celsius:.1f} C ")
        mean_humidity = mean(field_7a)
        print(f"mean_humidity: {mean_humidity:.1f} %")

        # plotting graphs as per requirement
        x_values_field_1 = range(len(field_1a))
        x_values_field_2 = range(len(field_2a))
        x_values_field_3 = range(len(field_3a))
        x_values_field_6_in_celsius = range(len(field_6_in_celsius))
        x_values_field_7a = range(len(field_7a))

        #plot for PM 1.0 data
        plt.subplot(3, 2, 1)
        plt.plot(x_values_field_1, field_1a, 'rd-')
        plt.axhline(y=mean_field1, color='r', linestyle='--')
        plt.xlabel('sample')
        plt.ylabel('(ATM)')
        plt.title('PM 1.0(ATM)')

        #plot for PM 2.5 data
        plt.subplot(3, 2, 2)
        plt.plot(x_values_field_2, field_2a, 'ko-')
        plt.axhline(y=mean_field2, color='black', linestyle='--')
        plt.xlabel('sample')
        plt.ylabel('(ATM)')
        plt.title('PM 2.5(ATM)')

        #plot for PM 10 data
        plt.subplot(3, 2, 3)
        plt.plot(x_values_field_3, field_3a, 'bo-')
        plt.axhline(y=mean_field3, color='b', linestyle='--')
        plt.xlabel('sample')
        plt.ylabel('(ATM)')
        plt.title('PM 10(ATM)')

        #plot for temperature
        plt.subplot(3, 2, 4)
        plt.plot(x_values_field_6_in_celsius, field_6_in_celsius, 'green')
        plt.axhline(y=avg_temp_in_celsius, color='g', linestyle='--')
        plt.xlabel('date')
        plt.ylabel('Temperature')
        plt.title('Temperature in Celsius')

        #plot for humidity
        plt.subplot(3, 2, 5)
        plt.plot(x_values_field_7a, field_7a, 'magenta')
        plt.axhline(y=mean_humidity, color='m', linestyle='--')
        plt.xlabel('date')
        plt.ylabel('Humidity')
        plt.title('Humidity')

        plt.tight_layout()
        plt.show()
        break


