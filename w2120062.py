#Author: K.M.G.N.Thinara Senarathne
#Date:27/1/2024
#Student ID:20240628 / w2120062

import csv
from tkinter import *

# Task A: Input Validation
def validate_date_input():
    """
    Prompts the user for a date in DD MM YYYY format, validates the input for:
    - Correct data type
    - Correct range for day, month, and year
    """
    
    # cheking the day
    def input_Day():
        """
        Prompts the user to input the day of the survey in DD format.
        Validates:
        - The input is a two-digit integer (DD)
        - The day is in the range 01–31
        """
        while True:
            Day=input("Please enter the day of the survey in the format DD: ")
            
            if not Day.isdigit():#checking whether input is an integer or not
                print("Please enter integers only!")
                continue
            
            if len(Day) != 2:#cheking whether the input in the format of dd
                print("Your input should be in the format DD!")
                continue
            
            if not (int(Day) >= 1 and int(Day) <= 31):#cheking whther the input in the range of 1 and 31
                print("Input must be in the range 01-31")
                continue
            break
        return Day
                

    
    # cheking the month
    def input_Month():
        """
        Prompts the user to input the month of the survey in MM format.
        Validates:
        - The input is a two-digit integer (MM)
        - The month is in the range 01–12
        """        
        while True:
            Month=input("Please enter the month of the survey in the format MM: ")
            
            if not Month.isdigit():#checking whether the input is a integer or not
                print("Please enter integers only!")
                continue
            
            if len(Month) != 2:#checking whether the input is in the correct formate
                print("Your input should be in the format MM!")
                continue
            
            if not (int(Month) >= 1 and int(Month) <= 12):#checking whethr the input is in the correct range
                print("Input must be in the range 01-12")
                continue
            break        
        return Month
    
    def check_dates_in_range(day,month):
        while True:
            if month in [4,6,9,11] and day > 30:
                print("This month only have 30 days!Please input it again")
                day = input_Day() 
                month = input_Month()
            break
        
    # Validates and returns the year of the survey in four-digit format (2000-2024).
    def input_Year():   
        """
        Prompts the user to input the year of the survey in YYYY format.
        Validates:
        - The input is a four-digit integer
        - The year is in the range 2000–2024
        """   
        while True:   
            Year=input("Please enter the year of the survey in the format YYYY: ")
            
            if not Year.isdigit():
                print("Please enter integers only!")
                continue
            
            if not(int(Year)>=2000 and int(Year)<=2024):
                print("Input must be in the range 2000-2024")
                continue
            break
        return Year
    
        
    
    # Checks if the given year is a leap year and validates the day accordingly.
    def LeapYear(day,month,year):
        """
        Validates the combination of day, month, and year for correctness.
        Handles:
        - Leap year-specific rules for February
        - Ensures the day does not exceed the valid range for each month
        """
        
        while True:        
            if ((year)%4 != 0 and (year)%100 == 0) or (year)%400 != 0:
                if (month) == 2 and (day) >= 29: 
                    print("This is not a leap year!Let's try again!")
                    day=str(input_Day())
                    month=str(input_Month())
                    year=str(input_Year())
                    LeapYear(int(day),int(month),int(year))
                break
    day=str(input_Day())
    month=str(input_Month())
    check_dates_in_range(int(day),int(month))
    year=str(input_Year())
    LeapYear(int(day),int(month),int(year))
    
    
    # Create the file path for the survey data file.

    file_path=("traffic_data"+day+month+year+".csv")
    return file_path


def validate_continue_input():
    """
    Prompts the user to decide whether to load another dataset:
    - Validates "Y" or "N" input
    """
    while True:
        reenter=(input("Do you want to select another data file for a different date? Y/N (Please enter “Y” or “N”): "))
        if reenter.upper()=="N":
            print("End of run")
            return "N"
        elif reenter.upper()=="Y":
            return "Y"
        else:
            print("invalid input. (Please enter “Y” if yes or “N” if no)")
            


# Task B: Processed Outcomes
def process_csv_data(file_path):

    """
    Processes the CSV data for the selected date and extracts:
    - Total vehicles
    - Total trucks
    - Total electric vehicles
    - Two-wheeled vehicles, and other requested metrics
    """
    
    try:
        # Open the CSV file
        file=open(file_path,"r") 

        # Display file information
        print("\n")
        print("*"*27)
        print("data file selected is "+file_path)
        print("*"*27)

        # Initialize variables for required metrics
        total_vehicles=-1
        total_trucks=0
        total_scooters=0
        total_bicycles=0
        total_electric_vehicles=0
        total_two_wheeled=0
        scooters_ElmAvenue=0
        buses_North_ElmAvenue_RabbitRoad=0
        without_turning=0  
        total_over_speeds=0
        total_ElmAvenue=0
        total_HanleyHighway=0
        peakHour_Vehicles_HanleyHighway=0
        peak_TrafficHours_HanleyHighway=0 
        total_Rain_Hours=0
        HanleyTraffic_hourly=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        RainData_hourly=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

        # Process the file line by line
        for line in file:
            total_vehicles+=1
            list=line.strip().split(",")
            
            # Count straight-through vehicles
            if list[3]==list[4]:
                    without_turning+=1

            # Count overspeeding vehicles        
            if list[6].isdigit() and list[7].isdigit():
                if int(list[6])<int(list[7]):
                    total_over_speeds+=1

            # Count vehicles at Elm Avenue and Hanley Highway junctions      
            if list[0]=="Elm Avenue/Rabbit Road":
                total_ElmAvenue+=1
            
            # Count vehicles at Elm Avenue and Hanley Highway junctions
            if list[0]=="Hanley Highway/Westway":
                total_HanleyHighway+=1    
            
            # Count buses heading north on Elm Avenue/Rabbit Road
            if list[0]=="Elm Avenue/Rabbit Road" and list[4]=="N" and list[8]=="Buss":
                        buses_North_ElmAvenue_RabbitRoad+=1
            
            # Count scooters on Elm Avenue/Rabbit Road
            if list[0]=="Elm Avenue/Rabbit Road" and list[8]=="Scooter":
                scooters_ElmAvenue+=1

            # Count total number of trucks
            if list[8]=="Truck":
                total_trucks+=1

            # Count total number of scooters
            if list[8]=="Scooter":
                total_scooters+=1

            # Count total number of bicycles
            if list[8]=="Bicycle":
                total_bicycles+=1

            # Count total number of electric vehicles
            if list[9]=="True":
                total_electric_vehicles+=1

            # Count total number of 2 wheeled vehicles
            if list[8]=="Bicycle" or list[8]=="Motorcycle" or list[8]=="Scooter":
                total_two_wheeled+=1

            
            for n in range(24): # Format hour as two digits
                    # Count hourly vehicles on Hanley Highway and rain data
                    if n<10:
                        if list[2].startswith("0"+str(n)):
                            if list[0]=="Hanley Highway/Westway":
                                HanleyTraffic_hourly[n]+=1        
                    else:
                        if list[2].startswith(str(n)):
                            if list[0]=="Hanley Highway/Westway":
                                HanleyTraffic_hourly[n]+=1

            # Calculate total rain hours
                    if n<10:
                        if list[2].startswith("0"+str(n)):
                            if list[5]=="Heavy Rain" or list[5]=="Light Rain":
                                RainData_hourly[n]+=1        
                    else:
                        if list[2].startswith(str(n)):
                            if list[5]=="Heavy Rain" or list[5]=="Light Rain":
                                RainData_hourly[n]+=1
                
            total_Rain_Hours=24-(RainData_hourly.count(0))
                    
                    
                               
        if total_vehicles != 0:
            truck_Percentage=(round((((total_trucks)/(total_vehicles))*100)))
        else:
            truck_Percentage=str(0)
             
        if total_ElmAvenue != 0: 
            scooter_Percentage_ElmAvenueRabbitRoad=str((int(((scooters_ElmAvenue)/(total_ElmAvenue))*100)))
        else:
             scooter_Percentage_ElmAvenueRabbitRoad=str(0)


        average_Bicycles_PerHour=(round((total_bicycles)/(24)))
        
        peakHour_Vehicles_HanleyHighway=max(HanleyTraffic_hourly)
        
        peak_TrafficHours_HanleyHighway=str(HanleyTraffic_hourly.index(peakHour_Vehicles_HanleyHighway))+":00 and "+str(HanleyTraffic_hourly.index(peakHour_Vehicles_HanleyHighway)+1)+":00"


        

        file.close() # Close the file after processing

        # Returning outcomes
        outcomes=[ 
            total_vehicles,
            total_trucks,
            total_electric_vehicles,
            total_two_wheeled,
            buses_North_ElmAvenue_RabbitRoad,
            without_turning,
            truck_Percentage,
            average_Bicycles_PerHour,
            total_over_speeds,
            total_ElmAvenue,
            total_HanleyHighway,
            scooter_Percentage_ElmAvenueRabbitRoad,
            peakHour_Vehicles_HanleyHighway,
            peak_TrafficHours_HanleyHighway,
            total_Rain_Hours
        ]

        return outcomes

    except FileNotFoundError:
        print("")
        print("Oops! File not found. Double-check the directory and try again.")
        print("")
        runProgram()


def display_outcomes(outcomes):
    """
    Displays the calculated outcomes in a clear and formatted way.
    """
    #print outputs

    print("The total number of vehicles recorded for this date is",outcomes[0])
    print("The total number of trucks recorded for this date is",outcomes[1])
    print("The total number of electric vehicles recorded for this date is",outcomes[2])
    print("The number of two-wheeled vehicles recorded for this date is",outcomes[3])
    print("The total number of buses leaving Elm Avenue Rabbit Road Junction heading north is",outcomes[4])
    print("The total number of vehicles passing through both junctions without turning left or right is",outcomes[5])
    print("The percentage of all vehicles recorded that are trucks for the selected date is",outcomes[6],"%")
    print("The average number of bicycles per hour for the selected date is",outcomes[7])
    print("")
    
    print("The total number of vehicles recorded as over the speed limit for the selected date is",outcomes[8])
    print("The total number of vehicles recorded through only Elm Avenue Rabbit Road Junction for the selected date is",outcomes[9])
    print("The total number of vehicles recorded through only Hanley Highway Westway Junction for the selected date is",outcomes[10])
    print(outcomes[11]+"%"+" of vehicles recorded through Elm Avenue/Rabbit Road are scooters.")
    print("")
    print("The number of vehicles recorded in the peak hour on Hanley Highway Westway is",outcomes[12])
    print("The time or times of the peak traffic hour on Hanley Highway Westway are",outcomes[13])
    print("The total number of hours of rain on the selected date is",outcomes[14])
    print("")


# Task C: Save Results to Text File
def save_results_to_file(outcomes,file_name="results.txt"):
    """
    Saves the processed outcomes to a text file and appends if the program loops.
    """
    # Open the file        
    resultFile=open(file_name,"a")

    # Write the outcomes to the file
    resultFile.write("The total number of vehicles recorded for this date is "+str(outcomes[0])+"\n")
    resultFile.write("The total number of trucks recorded for this date is "+str(outcomes[1])+"\n")
    resultFile.write("The total number of electric vehicles recorded for this date is "+str(outcomes[2])+"\n")
    resultFile.write("The number of two-wheeled vehicles recorded for this date is "+str(outcomes[3])+"\n")
    resultFile.write("The total number of buses leaving Elm Avenue Rabbit Road Junction heading north is "+str(outcomes[4])+"\n")
    resultFile.write("The total number of vehicles passing through both junctions without turning left or right is "+str(outcomes[5])+"\n")
    resultFile.write("The percentage of all vehicles recorded that are trucks for the selected date is "+str(outcomes[6])+"%"+"\n")
    resultFile.write("The average number of bicycles per hour for the selected date is "+str(outcomes[7])+"\n")
    resultFile.write("")
    resultFile.write("The total number of vehicles recorded as over the speed limit for the selected date is " +str(outcomes[8])+"\n")
    resultFile.write("The total number of vehicles recorded through only Elm Avenue Rabbit Road Junction for the selected date is "+str(outcomes[9])+"\n")
    resultFile.write("The total number of vehicles recorded through only Hanley Highway Westway Junction for the selected date is "+str(outcomes[10])+"\n")
    resultFile.write(str(outcomes[11]) + "%"+" of vehicles recorded through Elm Avenue/Rabbit Road are scooters."+"\n")
    resultFile.write("")
    resultFile.write("The number of vehicles recorded in the peak hour on Hanley Highway Westway is "+str(outcomes[12])+"\n")
    resultFile.write("The time or times of the peak traffic hour on Hanley Highway Westway are "+str(outcomes[13])+"\n")
    resultFile.write("The total number of hours of rain on the selected date is "+str(outcomes[14])+"\n")
    resultFile.write("")
    resultFile.write("*"*27+"\n")
    resultFile.write("\n")

    resultFile.close()  # Close the file after writing


# Task D: Histogram Display
def process_csv_data_for_histogram(file_path):
    """Process the CSV file and return the data needed for visualization"""
    try:
        with open(file_path, "r") as file:
            reader = csv.DictReader(file)
            
            # Initialize data structures
            junction_hourly_data = {
                "Elm Avenue/Rabbit Road": [0] * 24,
                "Hanley Highway/Westway": [0] * 24
            }
            
            # Process each row
            for row in reader:
                junction = row.get("JunctionName", "")
                if junction in junction_hourly_data:
                    time_str = row.get("timeOfDay", "")
                    if ":" in time_str:
                        hour = int(time_str.split(":")[0])
                        if 0 <= hour < 24:
                            junction_hourly_data[junction][hour] += 1

            return junction_hourly_data

    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return None

class HistogramApp:
    def __init__(self, traffic_data, date):
        """
        Initializes the histogram application with the traffic data and selected date.
        """
        self.traffic_data = traffic_data
        self.date = date
        self.root = Tk()
        self.canvas = None  # Will hold the canvas for drawing

    def setup_window(self):
        """
        Sets up the Tkinter window and canvas for the histogram.
        """
        self.root.geometry('1500x900')
        self.root.title(f'Histogram')

    def draw_histogram(self):
        """
        Draws the histogram with axes, labels, and bars.
        """
        histogram_height = 700
        histogram_width = 1340
        self.canvas = Canvas(self.root, width=histogram_width, height=histogram_height, bg='white')
        self.canvas.pack()
        self.canvas.create_text(500, 30, text=f'Histogram of Vehicle Frequency per Hour {self.date}', font=('Arial',16,'bold'))
        self.canvas.create_line(50, histogram_height - 50, histogram_width - 50, histogram_height - 50, fill='black')
        self.add_bars()
        self.add_legend()

    
    def draw_histogram(self):
        """
        Draws the histogram with axes, labels, and bars.
        """
        canvas_height = 700
        canvas_width = 1340
        self.canvas = Canvas(self.root, width=canvas_width, height=canvas_height, bg='white')
        self.canvas.pack()
        self.canvas.create_text(500, 30, text=f'Histogram of Vehicle Frequency per Hour {self.date}', font=('Arial',16,'bold'))
        self.canvas.create_line(50, canvas_height - 50, canvas_width - 50, canvas_height - 50, fill='black')
        self.add_bars()
        self.add_legend()
        
    # Draw bars
    def add_bars(self):
        """
        Draws the bars for each junction data (Elm Avenue/Rabbit Road, Hanley Highway/Westway).
        """
        #Canvas dimensions and margins
        height = 680
        width = 1300
        x_margin = 60
        y_margin = 30
        
        #bar width and spacing
        bar_width = 20
        spacing = 6
        
        #maximum bar height(scaled to canvas height)
        max_bar_height = height - 7*y_margin
        
        #Data Points for two junctions(hours:values for elm and Hanley)
        traffic_data_elm = self.traffic_data['Elm Avenue/Rabbit Road']
        traffic_data_hanley = self.traffic_data['Hanley Highway/Westway']
        
        #Determine the max value across both junction
        max_value = max(max(traffic_data_elm), max(traffic_data_hanley))
        
        # Starting x position for the bars
        x_position = x_margin 
    
        for hour in range(24):
            # Calculate scaled height for Elm
            elm_value = traffic_data_elm[hour]
            elm_bar_height = (elm_value / max_value) * max_bar_height
            
            # Calculate scaled height for Hanley
            hanley_value = traffic_data_hanley[hour]
            hanley_bar_height = (hanley_value / max_value) * max_bar_height
            
            # Elm bar coordinates
            x1_elm = x_position
            y1_elm = height - y_margin - elm_bar_height
            x2_elm = x_position + bar_width
            y2_elm = height - y_margin
            
            # Hanley bar coordinates (shifted by bar width + spacing)
            x1_hanley = x_position + bar_width #+ spacing
            y1_hanley = height - y_margin - hanley_bar_height
            x2_hanley = x_position + 2*bar_width + spacing #- 5
            y2_hanley = height - y_margin
            
            # Create Elm bar (rectangle)
            self.canvas.create_rectangle(x1_elm, y1_elm, x2_elm, y2_elm, fill='#F0FFFF')
            
            # Create Hanley bar (rectangle)
            self.canvas.create_rectangle(x1_hanley, y1_hanley, x2_hanley, y2_hanley, fill='#40826D')
            
            
            # Add y-value label on top of Elm bar
            self.canvas.create_text((x1_elm + x2_elm) // 2, y1_elm - 10,
                                    text=str(elm_value), font=('Arial', 10), fill='black')
            
            # Add y-value label on top of Hanley bar
            self.canvas.create_text((x1_hanley + x2_hanley) // 2, y1_hanley - 10,
                                    text=str(hanley_value), font=('Arial', 10), fill='black')

            
            
            
            # Adding x-axis labels for both bars
            self.canvas.create_text(bar_width//2, height - y_margin + 15,
                                    text=str(hour), font=('Arial', 10), fill='black')
            self.canvas.create_text(x_position + bar_width//2 + spacing + bar_width//2, height - y_margin + 15,
                                    text=str(hour), font=('Arial', 10), fill='black')
            
            # Update x_position for the next set of bars (both Elm and Hanley)
            x_position += 2*bar_width + 2 * spacing
            
    def add_legend(self):
        """
        Draw the legends
        """
        height = 700
        width = 500
        y_margin = 20
        legend_x = width - 50  # X position of the legend
        legend_y = y_margin + 30  # Y position of the legend
        
        # Elm Legend (red color)
        self.canvas.create_rectangle(legend_x, legend_y, legend_x + 20, legend_y + 20, fill='#F0FFFF')
        self.canvas.create_text(legend_x+100 , legend_y + 10 , text='Elm Avenue/Rabbit Road', font=('Arial', 10), fill='black')
        
        # Hanley Legend (Green color)
        self.canvas.create_rectangle(legend_x, legend_y + 30, legend_x + 20, legend_y + 50, fill='#40826D')
        self.canvas.create_text(legend_x + 100, legend_y + 40, text='Hanley Highway/Westway', font=('Arial', 10), fill='black')
        

    def run(self):
        """
        Runs the Tkinter main loop to display the histogram.
        """
        self.setup_window()
        self.draw_histogram()
        self.root.mainloop()

# Task E: Code Loops to Handle Multiple CSV Files
class MultiCSVProcessor:
    def __init__(self):
        """
        Initializes the application for processing multiple CSV files.
        """
        self.current_data = None
            

    def load_csv_file(self, file_path):
        """
        Loads a CSV file and processes its data.
        """
        self.current_data = self.read_csv(file_path)
        

    def clear_previous_data(self):
        """
        Clears data from the previous run to process a new dataset.
        """
        print("Clearing previous data.")
        self.current_data = []  # Reset current_data to an empty list


    def handle_user_interaction(self):
        """
        Handles user input for processing multiple files.
        """
        while True:
            file_path = input("Enter the path to the CSV file (or 'exit' to quit): ")
            if file_path.lower() == 'exit':
                print("Exiting the CSV processor.")
                break  # Exit the user interaction loop
            
            # Proceed to load the CSV file
            data = self.load_csv_file(file_path)
            if data is not None:
                print(f"Loaded data: {data}")  # Replace with any processing you'd like to do with the data

            # Ask the user if they want to process another file
            process_another = validate_continue_input()
            if process_another == 'N':
                break

    def process_files(self):
        """
        Main loop for handling multiple CSV files until the user decides to quit.
        """
        print("Welcome to the Multi CSV Processor!")
        while True:
            self.clear_previous_data()  # Clear any previous data
            self.handle_user_interaction()  # Handle user input and processing
            # Check if user wants to continue or exit after processing
            if validate_continue_input() != 'Y':
                print("Thank you for using the Multi CSV Processor. Goodbye!")
                break
            
def validate_continue_input():
    """
    Prompts the user to decide whether to continue or not.
    Validates "Y" or "N" input.
    """
    while True:
        reenter = input("Do you want to select another data file for a different date? Y/N (Please enter 'Y' or 'N'): ")
        if reenter.upper() == "N":
            print("End of run.")
            return "N"
        elif reenter.upper() == "Y":
            return "Y"
        else:
            print("Invalid input. (Please enter 'Y' if yes or 'N' if no)")


def runProgram():
    while True:
        file_path = validate_date_input()
        
        outcomes = process_csv_data(file_path)
        display_outcomes(outcomes)
        
        save_results_to_file(outcomes, file_name="results.txt")
        
        # Process data for histogram
        traffic_data = process_csv_data_for_histogram(file_path)
        if traffic_data:
            #ensure the efile name has at least 10 characters
            date_part = file_path.split('.')[0][-10:]
            if len(date_part) < 10:
                print("Error: File name must contain at least 10 characters in the format DDMMYYYY.")
                continue  # Skip this file and ask for another one
            else:
                #Create the histogram window
                app = HistogramApp(traffic_data, date_part)
                app.run()  # Start the Tkinter loop
        else:
            print("No traffic data available to display histogram.")
        #ask if the user want to proscess another or exit
        exitOrNot = validate_continue_input()
        if exitOrNot == "N":
            break#exit the loop and end the program


# Start the program by calling the runProgram function
runProgram()

            
