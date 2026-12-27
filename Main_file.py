#**************************************************************************

#**************************************************************************

#importing libraries
import RPi.GPIO as RPi
import time
import numpy as np
import dht11
import json
import requests
import thingspeak
from collections import deque
import matplotlib.pyplot as plt
from statistics import mean
from Adafruit_LED_Backpack import SevenSegment
from luma.core.interface.serial import spi, noop
from luma.led_matrix.device import max7219
from luma.core.render import canvas

# Reading sensor cloud data from public thingspeak channel id 343018
data_cloud = requests.get('https://thingspeak.com/channels/343018/feed.json')
data_cloud = str(data_cloud.text)
# Conversion of string message to a JSON message object
data_cloud_json = json.loads(data_cloud)
# Getting a channel from the JSON message
channels = data_cloud_json['channel']
# Getting the feeds from the selected channel
feeds = data_cloud_json['feeds']


# We have divided the assignment into four sections,
# and using the code below, we can execute any section as needed

if __name__ == '__main__':
    print("Choose a section of assignment to execute:")
    print("1. Assignment Section 1")
    print("2. Assignment Section 2")
    print("3. Assignment Section 3")
    print("4. Assignment Section 4")
    # select required assignment section number for execution
    Selected_Section = input("Enter the assignment section number (1, 2, 3, 4): ")

    if Selected_Section == '1':
        exec(open("assignmentPart_1.py").read())
    elif Selected_Section == '2':
        exec(open("../MPBS/Assignment final documentation/MPBS_assignment_Rakshith/assignmentPart_2.py").read())
    elif Selected_Section == '3':
        exec(open("../MPBS/Assignment final documentation/MPBS_assignment_Rakshith/assignmentPart_3.py").read())
    elif Selected_Section == '4':
        exec(open("../MPBS/Assignment final documentation/MPBS_assignment_Rakshith/assignmentPart4_1.py").read())
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
