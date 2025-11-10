from file_organizer import organize_files
from web_scraper import scrape_quotes
from email_automation import send_email
from system_monitor import monitor_system

def main():
    print("""
    ===========================
    🧠 Automation Suite Menu
    ===========================
    1. File Organizer
    2. Web Scraper
    3. Email Automation
    4. System Monitor
    5. Exit
    """)

    while True:
        choice = input("Enter your choice: ")

        if choice == '1':
            path = input("Enter folder path: ")
            organize_files(path)
        elif choice == '2':
            scrape_quotes()
        elif choice == '3':
            send_email()
        elif choice == '4':
            monitor_system()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid option! Try again.")

if __name__ == "__main__":
    main()