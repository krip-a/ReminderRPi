import time
import datetime

def remind():
        while True:
                trigger_buzzer()
                log_event()
                time.sleep(10)
def wait():
        pass

def trigger_buzzer():
        print("Reminder: Be Alert!!!")


def log_event():
        currentTime = datetime.datetime.now()
        formattedTime = currentTime.strftime('%Y-%m-%d %H:%M:%S')
        with open("recordTime.txt", "a", encoding = "utf-8") as f:
                f.write(f"{formattedTime} : Alert Triggered \n")
def main():
        remind()

if __name__ == "__main__":
        main()

