import requests

#Create scoreboard (failed logins)
suspect_scoreboard = {}

#Open the diary
with open("evidence.log", "r") as diary:
    #Read it line by line
    for line in diary:
        if "Failed" in line:
            words = line.split()# "splits" the line into words and finds the IP at the end
            ip_address = words[-1] #the very last word in line

        # If the IP is already on our scoreboard, add 1 point
            if ip_address in suspect_scoreboard:
                suspect_scoreboard[ip_address] += 1

        # If it's a new IP, put it on the board with 1 point
            else:
                suspect_scoreboard[ip_address] = 1

print("--- FINAL SUSPECT LIST ---")
for ip, count in suspect_scoreboard.items():
    print(f"Suspect IP: {ip} | Total Failed Attempts: {count}")

#new file alerts.txt to write our report
with open("alerts.txt", "w") as report:
    report.write("--- INTERNATIONAL SECURITY REPORT ---\n")

    # check every suspect
    for ip, count in suspect_scoreboard.items():
        if count >= 3:
            #Geolocation API
            response = requests.get(f"http://ip-api.com/json/{ip}")
            data = response.json()

            # If api knows the country, get it. If not, say "Unknown"
            country = data.get("country", "Unknown/Internal")
            
            alert_message = f"DANGER: IP {ip} ({country}) failed {count} times!\n"
            report.write(alert_message) #write the message into our report
            print(f"Mapped {ip} to {country} and reported")

print("Mission Accomplished! Check alerts.txt one last time.")
