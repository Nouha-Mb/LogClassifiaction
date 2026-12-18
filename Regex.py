import re
def classify_with_regx(log_message):
    patterns={r"User User\d+ logged (in|out).": "User Action",
        r"Backup (started|ended) at .*": "System Notification",
        r"Backup completed successfully.": "System Notification",
        r"System updated to version .*": "System Notification",
        r"File .* uploaded successfully by user .*": "System Notification",
        r"Disk cleanup completed successfully.": "System Notification",
        r"System reboot initiated by user .*": "System Notification",
        r"Account with ID .* created by .*": "User Action"
        }
    for i,label in patterns.items():
        if re.search(i,log_message,re.IGNORECASE):
            return label
    return None
if __name__ == '__main__':
    print(classify_with_regx("Backup completed successfully."))