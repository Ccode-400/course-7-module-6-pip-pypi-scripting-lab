from datetime import datetime


def generate_log(log_data):
    """
    Creates a log file named with today's date and writes
    each log entry on a new line.

    Args:
        log_data (list): List of log entries

    Returns:
        str: Generated filename

    Raises:
        ValueError: If log_data is not a list
    """

    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    return filename


if __name__ == "__main__":
    sample_logs = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    filename = generate_log(sample_logs)
    print(f"Log written to {filename}")