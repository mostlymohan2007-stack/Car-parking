from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Simple in-memory parking state for demo purposes
parking = {
    "capacity": 10,
    "occupied": 0,
    "vehicles": {},  # Dictionary to track parked vehicles: {plate: entry_time}
    "history": []  # list of tuples (action, plate, timestamp)
}


@app.route('/')
def index():
    spots_left = parking['capacity'] - parking['occupied']
    return render_template('index.html', parking=parking, spots_left=spots_left)


@app.route('/entry', methods=['GET', 'POST'])
def entry():
    message = None
    if request.method == 'POST':
        plate = request.form.get('plate', '').strip().upper()
        if not plate:
            message = 'License plate is required.'
        elif parking['occupied'] >= parking['capacity']:
            message = 'Parking is full.'
        elif plate in parking['vehicles']:
            message = f'Vehicle {plate} is already in the parking lot.'
        else:
            try:
                from datetime import datetime
                entry_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                parking['vehicles'][plate] = entry_time
                parking['occupied'] = len(parking['vehicles'])
                parking['history'].append(('entry', plate, entry_time))
                
                # Calculate spot number (just using the current count for simplicity)
                spot_number = parking['occupied']
                
                return render_template('entry.html', 
                                   message=f'Success! Vehicle {plate} has been parked.',
                                   plate=plate,
                                   entry_time=entry_time,
                                   spot_number=spot_number,
                                   parking=parking)
            except Exception as e:
                print(f"Error in entry: {str(e)}")
                message = f'Error processing entry: {str(e)}'
    return render_template('entry.html', message=message, parking=parking)


@app.route('/exit', methods=['GET', 'POST'])
def exit_vehicle():
    message = None
    if request.method == 'POST':
        plate = request.form.get('plate', '').strip().upper()
        print(f"Exit attempt for plate: {plate}")  # Debug print
        print(f"Current vehicles: {parking['vehicles']}")  # Debug print
        
        if not plate:
            message = 'License plate is required.'
        elif not parking['vehicles']:  # Check if vehicles dictionary is empty
            message = 'No cars in the parking lot.'
        elif plate not in parking['vehicles']:
            message = f'Vehicle {plate} not found in parking lot.'
        else:
            try:
                from datetime import datetime
                exit_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                entry_time = parking['vehicles'].pop(plate, None)
                parking['occupied'] = len(parking['vehicles'])
                # Calculate duration and charge (example values)
                from datetime import datetime
                entry_dt = datetime.strptime(entry_time, "%Y-%m-%d %H:%M:%S")
                exit_dt = datetime.strptime(exit_time, "%Y-%m-%d %H:%M:%S")
                duration = str(exit_dt - entry_dt)
                hours = (exit_dt - entry_dt).total_seconds() / 3600
                charge = f"₹{min(100, max(20, int(hours * 20)))}"  # Example: ₹20 per hour, min ₹20, max ₹100
                
                parking['history'].append(('exit', plate, exit_time, entry_time))
                print(f"Successfully exited vehicle {plate}")  # Debug print
                return render_template('exit.html', 
                                   message=f'Success! Vehicle {plate} has exited.',
                                   plate=plate,
                                   duration=duration,
                                   charge=charge,
                                   parking=parking)
            except Exception as e:
                print(f"Error in exit_vehicle: {str(e)}")  # Debug print
                message = f'Error processing exit: {str(e)}'
    
    return render_template('exit.html', message=message, parking=parking)


@app.route('/status')
def status():
    spots_left = parking['capacity'] - parking['occupied']
    return render_template('status.html', 
                         parking=parking,
                         vehicles=parking['vehicles'],
                         history=parking['history'],
                         spots_left=spots_left,
                         capacity=parking['capacity'])


if __name__ == '__main__':
    app.run(debug=True)
