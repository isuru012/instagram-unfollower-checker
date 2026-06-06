import time
import webbrowser

def open_profiles_with_sleep(start_from=35, how_many=10, sleep_time=4):
    file_path = "unfollowers_list.txt"

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # skip first 2 header lines
    usernames = [line.strip() for line in lines[2:] if line.strip()]

    total = len(usernames)
    print(f"Found {total} usernames.")

    # Convert human line number to Python index
    start_index = start_from - 1
    end_index = start_index + how_many

    selected_usernames = usernames[start_index:end_index]

    print(f"Opening from {start_from} to {start_from + len(selected_usernames) - 1}")

    for i, username in enumerate(selected_usernames, start=start_from):
        url = f"https://www.instagram.com/{username}/"
        print(f"{i}/{total} Opening: {username}")

        webbrowser.open_new_tab(url)

        print(f"Waiting {sleep_time} seconds...")
        time.sleep(sleep_time)

    print("Done opening selected profiles.")

if __name__ == "__main__":
    open_profiles_with_sleep(
        start_from=35,   # start from number 35
        how_many=10,     # open only 10 profiles
        sleep_time=5     # wait 4 seconds between each
    )