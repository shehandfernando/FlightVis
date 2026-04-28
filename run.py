from graphics import *
import csv

#Constants (From Table 2 and Table 3 in the CW Spec)
v_airports = ["LHR", "MAD", "CDG", "IST", "AMS", "LIS", "FRA", "FCO", "MUC", "BCN"]
v_airlines = ["BA", "AF", "AY", "KL", "SK", "TP", "TK", "W6", "U2", "FR", "A3", "SN", "EK", "OR", "IB", "LH"]

#Dictionary for the Histogram Title
AIRPORT_NAMES = {
    "LHR": "London Heathrow", "MAD": "Madrid Adolfo Suárez-Barajas",
    "CDG": "Charles De Gaulle International", "IST": "Istanbul Airport International",
    "AMS": "Amsterdam Schiphol", "LIS": "Lisbon Portela",
    "FRA": "Frankfurt Main", "FCO": "Rome Fiumicino",
    "MUC": "Munich International", "BCN": "Barcelona International"
}

#Task A
def get_valid_input():
    #Validate City Code
    while True:
        city_input = input("Please enter a three letter city code: ").strip()
        
        #Check Length
        if len(city_input) != 3:
            print(f"Insufficient code length. \nTry again. \n ")
            continue
            
        #Check if in allowed list
        if city_input.upper() not in v_airports:
            print(f"Unavailable city code. \nTry again. \n ")
            continue
            
        city_code = city_input.upper()
        break

    #Validate Year
    while True:
        year_input = input("Please enter the year required in the format YYYY: ").strip()
        
        # Check Type
        if not year_input.isdigit():
            print(f"Wrong data type please enter a four digit year value. \nTry again. \n ")
            continue
            
        # Check Range
        year_val = int(year_input)
        if year_val < 2000 or year_val > 2025:
            print(f"Out of range. \nPlease enter a value from 2000 to 2025 \nTry again. \n ")
            continue
            
        year_str = year_input
        break

    #Construct filename
    filename = f"{city_code}{year_str}.csv"
    return filename, city_code, year_str

def load_data(filename):
#Reads the CSV file and converts it into a list of lists.
    
    data_list = []
    try:
        with open(filename, 'r') as f:
            reader = csv.reader(f)
            data_list = list(reader)
            if len (data_list) > 0:
                data_list.pop(0) #Remove the header row (the first row) if the list is not empty
    except FileNotFoundError:
        print(f"Error: File {filename} not found in the current folder.")
        return []
    return data_list

#Task B
def process_outcomes(data_list):
    
    # Initialize the variables
    total_flights = len(data_list)
    term_two_count = 0
    under_600_count = 0
    af_count = 0
    temp_below_15_count = 0
    ba_count = 0
    af_delayed_count = 0
    rainy_hours = set() 
    destinations = {}   

    #Loop through every row in the data
    for row in data_list:
        
        #Terminal Two check
        if row[8] == "2":
            term_two_count += 1
            
        #Under 600 miles
        try:
            if int(row[5]) < 600: 
                under_600_count += 1
        except ValueError:
            pass 
            
        #Air France check
        flight_num = row[1]
        if flight_num.startswith("AF"):
            af_count += 1
            #AF Delayed check
            if row[2] != row[3]:
                af_delayed_count += 1
                
        #Temperature check
        weather = row[10]
        temp_str = ''.join(filter(str.isdigit, weather.split('C')[0]))
        if temp_str:
            if int(temp_str) < 15:
                temp_below_15_count += 1

        #British Airways check
        if flight_num.startswith("BA"):
            ba_count += 1

        #Rain check
        if "rain" in weather.lower():
            hour = row[2].split(":")[0]
            rainy_hours.add(hour)

        #Destination count
        dest = row[4]
        if dest in destinations:
            destinations[dest] += 1
        else:
            destinations[dest] = 1

    #CALCULATIONS
    
    #6. Avg BA flights per hour
    avg_ba = round(ba_count / 12, 2)
    
    #7. Percentage BA
    perc_ba = 0.0
    if total_flights > 0:
        perc_ba = round((ba_count / total_flights) * 100, 2)
        
    #8. Percentage AF Delayed
    perc_af_delay = 0.0
    if af_count > 0:
        perc_af_delay = round((af_delayed_count / af_count) * 100, 2)
        
    #9. Count unique rainy hours
    rain_hours_count = len(rainy_hours)
    
    #10. Least common destinations
    least_common_dests = []
    if destinations:
        min_freq = min(destinations.values())
        # First get the codes (e.g. "MAD")
        least_common_codes = [k for k, v in destinations.items() if v == min_freq]
        # Convert codes to Full Names using your global dictionary
        least_common_dests = [AIRPORT_NAMES.get(code, code) for code in least_common_codes]

    #Return results
    return {
        "total": total_flights,
        "term2": term_two_count,
        "under600": under_600_count,
        "af_total": af_count,
        "temp_low": temp_below_15_count,
        "avg_ba": avg_ba,
        "perc_ba": perc_ba,
        "perc_af_delay": perc_af_delay,
        "rain_hours": rain_hours_count,
        "least_dest": least_common_dests
    }

#Task C
def print_and_save_results(filename, airport_full, year, stats):
    # Create the formatted string exactly as shown in Task B/C example
    output_text = (
        f" \nFile {filename} selected"
        f"\nPlanes departing {airport_full} {year}"
        f"\n**************************************************"
        f"\nThe total number of flights from this airport was {stats['total']}"
        f"\nThe total number of flights departing Terminal Two was {stats['term2']}"
        f"\nThe total number of departures on flights under 600 miles was {stats['under600']}"
        f"\nThere were {stats['af_total']} Air France flights from this airport"
        f"\nThere were {stats['temp_low']} flights departing in temperatures below 15 degrees"
        f"\nThere was an average of {stats['avg_ba']} British Airways flights per hour from this airport"
        f"\nBritish Airways planes made up {stats['perc_ba']}% of all departures"
        f"\n{stats['perc_af_delay']}% of Air France departures were delayed"
        f"\nThere were {stats['rain_hours']} hours in which rain fell"
        f"\nThe least common destinations are {stats['least_dest']}"
        f"\n**************************************************"
        f"\n "
    )

    #Print to Screen
    print(output_text)

    #Save to File (Append mode 'a')
    with open("results.txt", "a") as f:
        f.write(output_text + "\n")

#Task D
def draw_histogram(data_list, airport_name, year):
    # Mapping for Full Airline Names (Required for Mark Scheme D2)
    airline_names = {
        "BA": "British Airways", "AF": "Air France", "AY": "Finnair",
        "KL": "KLM", "SK": "Scandinavian Airlines", "TP": "TAP Air Portugal",
        "TK": "Turkish Airlines", "W6": "Wizz Air", "U2": "easyJet",
        "FR": "Ryanair", "A3": "Aegean Airlines", "SN": "Brussels Airlines",
        "EK": "Emirates", "OR": "Qatar Airways", "IB": "Iberia", "LH": "Lufthansa"
    }

    # 1. Ask for Airline Code (Validation Loop)
    airline_input = ""
    first_attempt = True
    
    while True:
        prompt = "Enter a two-character Airline code to plot a histogram: "
        if not first_attempt:
            prompt = "Unavailable Airline code please try again: "
        
        airline_input = input(prompt).strip().upper()
        
        if airline_input in v_airlines:
            break
        else:
            print("Unavailable Airline code please try again.")
        first_attempt = False

    # 2. Process Data for Histogram
    hourly_counts = [0] * 12 
    
    for row in data_list:
        flight_num = row[1]
        if flight_num.startswith(airline_input):
            try:
                hour = int(row[2].split(":")[0])
                if 0 <= hour < 12:
                    hourly_counts[hour] += 1
            except ValueError:
                pass
                
    # 3. Draw with graphics.py
    win_width = 800
    win_height = 600
    win = GraphWin("Histogram", win_width, win_height)
    win.setBackground("mint cream") 

    # Title - Using the FULL Airline Name from dictionary
    airline_full = airline_names.get(airline_input, airline_input)
    title_text = f"Departures by hour for {airline_full} from {airport_name} {year}"
    title = Text(Point(win_width/2, 30), title_text)
    title.setSize(14)
    title.setStyle("bold")
    title.draw(win)

    # Axes
    origin_x = 100
    origin_y = 500
    Line(Point(origin_x, origin_y), Point(750, origin_y)).draw(win) # X Axis
    Line(Point(origin_x, origin_y), Point(origin_x, 50)).draw(win)  # Y Axis
    
    # Y-Axis Label
    Text(Point(60, 250), "Hours\n\n00:00\n  to\n12:00").draw(win)

    # Scale Calculation
    max_count = max(hourly_counts)
    if max_count == 0:
        max_count = 1 
    
    # Drawing parameters
    max_bar_height = 400
    bar_width = 40
    spacing = 15

    # Loop to draw bars
    for i in range(12):
        count = hourly_counts[i]
        
        bar_height = (count / max_count) * max_bar_height
        
        x1 = origin_x + 20 + (i * (bar_width + spacing))
        y1 = origin_y - bar_height
        x2 = x1 + bar_width
        y2 = origin_y
        
        bar = Rectangle(Point(x1, y1), Point(x2, y2))
        bar.setFill("pink")
        bar.setOutline("black")
        bar.draw(win)
        
        Text(Point(x1 + bar_width/2, origin_y + 20), f"{i:02d}").draw(win)
        
        if count >= 0:
            Text(Point(x1 + bar_width/2, y1 - 10), str(count)).draw(win)

    # Message to close
    print("Histogram generated. Click inside the window to close it.")
    try:
        win.getMouse()
        win.close()
    except Exception:
        pass 

def main():
    """
    Main Program Controller (Task E Loop)
    """
    while True:
        # 1. Validation (Task A)
        filename, city_code, year = get_valid_input()
        
        print(f"File {filename} selected")
        print("********")
        
        # 2. Load Data
        data_list = load_data(filename)
        
        if data_list:
            # 3. Process Data (Task B)
            stats = process_outcomes(data_list)
            
            # 4. Print & Save (Task C)
            full_airport_name = AIRPORT_NAMES.get(city_code, city_code)
            print_and_save_results(filename, full_airport_name, year, stats)
            
            # 5. Histogram (Task D)
            draw_histogram(data_list, full_airport_name, year)

        # 6. Task E: Loop Check
        again = input("Do you want to select a new data file? Y/N: ").strip()
        
        if again.upper() == "N":
            print("Thank you. End of run")
            break

#Run the main program
main()