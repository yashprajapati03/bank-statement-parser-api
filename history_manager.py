import os
import shutil
from datetime import datetime

HISTORY_FOLDER = "history"
MAX_HISTORY = 100


def create_history_folder() -> None:
    """
    Create the history folder if it does not already exist.
    """

    os.makedirs(HISTORY_FOLDER, exist_ok=True)


def create_request_folder() -> str:
    """
    Create a timestamp folder inside history and return its path.
    """

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    folder_path = os.path.join(HISTORY_FOLDER, timestamp)

    os.makedirs(folder_path)

    return folder_path


def save_error_file(request_folder: str, error_message: str) -> None:
    """
    Save the error message inside the request folder.
    """

    error_file_path = os.path.join(request_folder, "error.txt")

    with open(error_file_path, "w", encoding="utf-8") as file:

        file.write("Status : Failed\n\n")
        file.write("Reason :\n")
        file.write(error_message)


def cleanup_history() -> None:
    """
    Remove the oldest history folders when the
    configured history limit is exceeded.
    """

    folders = []

    for folder_name in os.listdir(HISTORY_FOLDER):

        folder_path = os.path.join(HISTORY_FOLDER, folder_name)

        if os.path.isdir(folder_path):
            folders.append(folder_path)

    folders.sort()

    while len(folders) > MAX_HISTORY:

        oldest_folder = folders.pop(0)

        shutil.rmtree(oldest_folder)
