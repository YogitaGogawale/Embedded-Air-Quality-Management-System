#**************************************************************************

#**************************************************************************

#import all the necessary libraries and data from assignment part 1 and 2
from assignmentPart_1 import *
from assignmentPart_2 import *

#GPIO pin configuration
left_pin = 25
right_pin = 19
RPi.setmode(RPi.BCM)
RPi.setup(left_pin, RPi.IN)
RPi.setup(right_pin, RPi.IN)

#Set up the serial connection for the Max7219 display
serial = spi(port=0, device=1, gpio=noop())
device = max7219(serial, cascaded=1, block_orientation=90, rotate=0)
#Initialize the Seven-Segment Display
SSD = SevenSegment.SevenSegment(address=0x70)
SSD.begin()


# Function to divide a sequence into specified number of parts
def split_sequence(sequence, num_parts):
    avg_len = len(sequence) / float(num_parts)
    parts = []
    end = 0.0
    while end < len(sequence):
        parts.append(sequence[int(end):int(end + avg_len)])
        end += avg_len
    return parts


# Function for scaling the data for displaying
def process_field_data(field_data, num_parts):
    # calling split_sequence function for splitting the sequence
    split_data = split_sequence(field_data, num_parts)
    # Calculating mean
    means = [mean(part) for part in split_data]
    # Scaling the mean values for display
    scaled_means = [int(round(6 * (mean_value / 100))) for mean_value in means]
    return means, scaled_means


# Function to process multiple fields (PM1.0,PM2.5,PM10,Temp,Humidity)
def process_all_fields():
    # List of fields to process
    fields = {
        'field_1': field_1a,        #PM1.0
        'field_2': field_2a,        #PM2.5
        'field_3': field_3a,        #PM10
        'field_6_in_celsius': list(field_6_in_celsius),     #Temperature
        'field_7': list(field_7a),      #Humidity
    }

    # Process each field and store the mean and scaled mean values
    processed_fields = {}
    for field_name, field_data in fields.items():
        means, scaled_means = process_field_data(field_data, 8)
        processed_fields[field_name] = {
            'means': means,
            'scaled_means': scaled_means
        }
        print(f"Mean of {field_name}: {means}")
        print(f"Scaled values for {field_name}: {scaled_means}")

    return processed_fields


# Run the field processing and print results
processed_fields = process_all_fields()

#scaled mean values used to display on the Max7219 or SSD.
scaledfield_1 = processed_fields['field_1']['scaled_means']
scaledfield_2 = processed_fields['field_2']['scaled_means']
scaledfield_3 = processed_fields['field_3']['scaled_means']
scaledfield_4 = processed_fields['field_6_in_celsius']['scaled_means']
scaledfield_5 = processed_fields['field_7']['scaled_means']
