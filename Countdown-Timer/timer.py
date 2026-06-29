import time


def main():
    print("Countdown Timer")
    try:
        seconds = int(input("Enter seconds: "))
    except ValueError:
        print("Enter a valid whole number.")
        return

    if seconds < 0:
        print("Seconds cannot be negative.")
        return

    while seconds:
        mins, secs = divmod(seconds, 60)
        print(f"{mins:02d}:{secs:02d}", end="\r")
        time.sleep(1)
        seconds -= 1

    print("00:00")
    print("Time is up!")


if __name__ == "__main__":
    main()
