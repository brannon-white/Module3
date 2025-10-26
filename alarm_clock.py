def main():
    try:
        current_time = int(input("Enter the current time (0-23 hours): "))
        
        if current_time < 0 or current_time > 23:
            print("Error: Time must be between 0 and 23 hours.")
            return
        
        hours_to_wait = int(input("Enter the number of hours to wait for the alarm: "))
        
        if hours_to_wait < 0:
            print("Error: Hours to wait cannot be negative.")
            return
        
        alarm_time = (current_time + hours_to_wait) % 24
        
        print("\n" + "="*45)
        print("24-HOUR CLOCK ALARM CALCULATOR")
        print("="*45)
        print(f"Current time:         {current_time:02d}:00")
        print(f"Hours to wait:        {hours_to_wait}")
        print(f"Alarm will go off at: {alarm_time:02d}:00")
        print("="*45)
        
        if alarm_time < 12:
            print(f"({alarm_time}:00 AM)")
        else:
            print(f"({alarm_time-12}:00 PM)")
            
    except ValueError:
        print("Error: Please enter valid whole numbers only.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()