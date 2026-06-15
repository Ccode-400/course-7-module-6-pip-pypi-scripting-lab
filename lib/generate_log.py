from datetime import datetime

def generate_log(log_data):
    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as f:
        for entry in log_data:
            f.write(f"{entry}\n")

    return filename