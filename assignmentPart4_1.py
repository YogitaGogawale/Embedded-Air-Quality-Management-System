#**************************************************************************

#**************************************************************************

#import all the necessary libraries and data from main file and assignment part 1, 2 and 4_1
from assignmentPart_1 import *
from assignmentPart_2 import *
from assignmentPart4_2 import *
from Main_file import *
import time

# List for button navigation
a = [0, 1, 2, 3, 4]
i = 0


#function to update the display digits
def update_display(value):
    # Convert rounded value to string for display
    StrMeasurement = str(int(10 * (round(value, 1))))
    for y in range(0, len(StrMeasurement)):
        if len(StrMeasurement) == 2:
            SSD.set_digit(y + 2, StrMeasurement[y], decimal=False)
            SSD.set_decimal(2, 1)
        elif len(StrMeasurement) >= 3:
            SSD.set_digit(y + 1, StrMeasurement[y], decimal=False)
            SSD.set_decimal(2, 1)
    SSD.write_display()


# Function to handle drawing the graph on a LED_Matrix
def draw_graph(bh_values):
    with canvas(device) as draw:
        for q in range(0, 8):
            try:
                draw.point([q, 7 - bh_values[q]], fill="white")
            except IndexError:
                print(f"Index error at graph point {q}, skipping.") # Error message if out of range
                continue        #Skip if any error occurs


# Function to handle left and right button navigation
def handle_buttons(i, max_index):
    # Checking if the right button is pressed
    if not RPi.input(right_pin):
        i = min(i + 1, max_index)
        print("Right button pressed")
        time.sleep(0.5)  # delay

    # Checking if the left button is pressed
    if not RPi.input(left_pin):
        i = max(i - 1, 0)
        print("Left button pressed")
        time.sleep(0.5)  # delay

    return i


# Function to display the data based on the index i
def display_data(i):
    if i == 0:
        update_display(mean_field1)
        draw_graph(scaledfield_1)
    elif i == 1:
        update_display(mean_field2)
        draw_graph(scaledfield_2)
    elif i == 2:
        update_display(mean_field3)
        draw_graph(scaledfield_3)
    elif i == 3:
        update_display(avg_temp_in_celsius)
        draw_graph(scaledfield_4)
    elif i == 4:
        update_display(mean_humidity)
        draw_graph(scaledfield_5)


try:
    while True:
        print("Waiting for button press...")

        # Display the current data and wait for the button press
        while True:
            with canvas(device) as draw:
                if 0 <= i < len(a):
                    draw.line([a[i], 0, a[i], 0], fill="white")

            time.sleep(0.1)  # Delay

            # Handle button presses and adjust index
            i = handle_buttons(i, len(a) - 1)

            # Display the data
            display_data(i)
            time.sleep(1.0)

except KeyboardInterrupt:
    print("Program interrupted.")
