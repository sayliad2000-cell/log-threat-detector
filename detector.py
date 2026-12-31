from datetime import datetime, timedelta

fails = {}

out = open("alerts.csv", "w")
out.write("time,ip,alert\n")

with open("logins.csv") as file:
    for line in file:
        parts = line.strip().split(",")
        ip = parts[2]
        status = parts[3]
        time = datetime.strptime(parts[0], "%Y-%m-%d %H:%M:%S")

        if status == "FAILED":
            recent = []
            for t in fails.get(ip, []):
                if time - t <= timedelta(minutes=10):
                    recent.append(t)

            recent.append(time)
            fails[ip] = recent

            if len(recent) == 3:
                print("ALERT: brute force from", ip)
                out.write(parts[0] + "," + ip + ",Brute force\n")

        if status == "SUCCESS" and (time.hour < 7 or time.hour >= 21):
            print("ALERT: unusual-hour login from", ip)
            out.write(parts[0] + "," + ip + ",Unusual-hour login\n")

out.close()