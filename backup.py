
import os
import shutil
import datetime

# Define folder paths
source_folder = "source"
backup_folder = "backups"
log_folder = "logs"

# Get current date and time
current_time = datetime.datetime.now()

# Create timestamp
timestamp = current_time.strftime("%Y%m%d_%H%M%S")

# Check whether source folder exists
if not os.path.exists(source_folder):

    print("Error: Source folder does not exist!")

else:

    # Get files from source folder
    files = os.listdir(source_folder)

    # Check whether source folder is empty
    if len(files) == 0:

        print("Source folder is empty. No backup created.")

    else:

        # Create backup folder
        new_backup_folder = os.path.join(
            backup_folder, "backup_" + timestamp
        )

        os.makedirs(new_backup_folder, exist_ok=True)
        os.makedirs(log_folder, exist_ok=True)

        copied_files = 0
        failed_files = 0

        # Copy files
        for file_name in files:

            source_path = os.path.join(source_folder, file_name)
            destination_path = os.path.join(
                new_backup_folder, file_name
            )

            if os.path.isfile(source_path):

                try:
                    shutil.copy2(source_path, destination_path)
                    copied_files += 1

                except OSError:
                    print("Failed to copy:", file_name)
                    failed_files += 1

        # Determine backup status
        if failed_files == 0:
            status = "SUCCESS"
        elif copied_files > 0:
            status = "PARTIAL SUCCESS"
        else:
            status = "FAILED"

        # Save backup report
        log_file = os.path.join(log_folder, "backup.log")

        with open(log_file, "a") as file:

            file.write("\n===== BACKUP REPORT =====\n")
            file.write(f"Date and Time: {current_time}\n")
            file.write(f"Files Backed Up: {copied_files}\n")
            file.write(f"Failed Files: {failed_files}\n")
            file.write(f"Backup Location: {new_backup_folder}\n")
            file.write(f"Backup Status: {status}\n")

        # Display backup report
        print("\n===== BACKUP REPORT =====")
        print("Date and Time:", current_time)
        print("Files Backed Up:", copied_files)
        print("Failed Files:", failed_files)
        print("Backup Location:", new_backup_folder)
        print("Backup Status:", status)

        print("\nBackup process completed!")
