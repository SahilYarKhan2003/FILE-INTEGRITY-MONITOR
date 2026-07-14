# Import required libraries
import os
import json
import logging
from datetime import datetime
from hash_utils import calculate_hash


# Folder that contains files to monitor
MONITOR_FOLDER = "monitored_files"

# File where hashes are stored
HASH_FILE = "hashes.json"

# Log file location
LOG_FILE = "logs/monitor.log"


# ----------------------------------------
# Configure Logging
# ----------------------------------------
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# ----------------------------------------
# Function to load previous hashes
# ----------------------------------------
def load_hashes():

    try:

        # If hashes.json exists
        if os.path.exists(HASH_FILE):

            with open(HASH_FILE, "r") as file:

                return json.load(file)

        # If file doesn't exist
        return {}

    except json.JSONDecodeError:

        print("Error: hashes.json is corrupted.")
        logging.error("hashes.json is corrupted.")

        return {}

    except Exception as e:

        print(f"Unexpected Error: {e}")
        logging.error(e)

        return {}


# ----------------------------------------
# Save latest hashes
# ----------------------------------------
def save_hashes(hashes):

    try:

        with open(HASH_FILE, "w") as file:

            json.dump(hashes, file, indent=4)

    except Exception as e:

        print(f"Error Saving Hashes : {e}")
        logging.error(e)


# ----------------------------------------
# Main File Scanner
# ----------------------------------------
def scan_files():

    print("\n========== FILE INTEGRITY MONITOR ==========\n")

    # Check if monitored folder exists
    if not os.path.exists(MONITOR_FOLDER):

        print("Monitored folder not found.")

        logging.error("Monitored folder not found.")

        return

    # Load old hashes
    previous_hashes = load_hashes()

    # Dictionary for latest hashes
    current_hashes = {}

    # Scan every file
    for filename in os.listdir(MONITOR_FOLDER):

        path = os.path.join(MONITOR_FOLDER, filename)

        if os.path.isfile(path):

            try:

                # Generate hash
                file_hash = calculate_hash(path)

                current_hashes[filename] = file_hash

                # Current Time
                current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                # New File
                if filename not in previous_hashes:

                    message = f"{current_time} [+] New File : {filename}"

                # Modified File
                elif previous_hashes[filename] != file_hash:

                    message = f"{current_time} [!] File Modified : {filename}"

                # Unchanged File
                else:

                    message = f"{current_time} [✓] File Unchanged : {filename}"

                print(message)

                logging.info(message)

            except Exception as e:

                print(f"Error Reading {filename}")

                logging.error(e)

    # Detect Deleted Files
    for filename in previous_hashes:

        if filename not in current_hashes:

            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            message = f"{current_time} [-] File Deleted : {filename}"

            print(message)

            logging.warning(message)

    # Save updated hashes
    save_hashes(current_hashes)

    print("\n========== SCAN COMPLETED ==========\n")


# ----------------------------------------
# Program Starts Here
# ----------------------------------------
if __name__ == "__main__":

    scan_files()