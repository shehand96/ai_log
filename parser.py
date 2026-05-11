import pandas as pd

def parse_logs(file):
    logs = []

    for line in file:
        parts = line.strip().split(" ", 3)

        if len(parts) >= 4:
            date = parts[0]
            time = parts[1]
            level = parts[2]
            message = parts[3]

            logs.append({
                "date": date,
                "time": time,
                "level": level,
                "message": message
            })

    return pd.DataFrame(logs)