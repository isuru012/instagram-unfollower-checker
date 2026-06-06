<<<<<<< HEAD
# Instagram Unfollower Checker

A simple Python workflow to find Instagram accounts that you follow but do not follow you back.

This project uses Instagram data export files, compares followers and following lists, and generates a text file containing accounts that are not following back.

## Features

- Reads Instagram `followers_1.json`
- Reads Instagram `following.json`
- Compares followers vs following using Python set operations
- Generates `unfollowers_list.txt`
- Opens selected profiles in browser batches
- Supports custom start position, batch size, and sleep time


## 1. Request Your JSON Data

First, grab your relationship data directly from Meta.

1. Go to your Instagram **Settings > Accounts Center**.
2. Select **Your information and permissions > Download your information**.
3. Click **Download or transfer information** and select your Instagram account.
4. Choose **Some of your information** and select **Followers and following**.
5. Set the format to **JSON**, date range to **All time**, and click **Create file**.

Once Instagram emails you the link, download and extract the ZIP file.

You only need these two files:

```text
followers_1.json
following.json
```

Place both files in the same folder as the Python scripts.

## 2. Generate the List

Place the two JSON files in the same directory as:

```text
get_unfollowers.py
```

Then run:

```bash
python get_unfollowers.py
```

This script reads your followers and following data, compares them, and creates:

```text
unfollowers_list.txt
```

## 3. Open Profiles in Batches

After generating the list, run:

```bash
python automation_script.py
```

You can edit this part inside `automation_script.py`:

```python
open_profiles_with_sleep(
    start_from=35,
    how_many=10,
    sleep_time=5
)
```

Meaning:

- `start_from=35` starts from profile number 35
- `how_many=10` opens only 10 profiles
- `sleep_time=5` waits 5 seconds between profiles

## Example Output

```text
Found 86 usernames.
Opening from 35 to 44
35/86 Opening: gayasha_02
Waiting 5 seconds...
36/86 Opening: grapher._____
Waiting 5 seconds...
```

## Requirements

No external Python libraries are required.

This project only uses built-in Python modules:

```python
json
time
webbrowser
```


## Disclaimer

This project is for personal data analysis and learning purposes only.

It does **not** automatically click unfollow buttons. It only opens profile pages in browser tabs so the user can manually review accounts.
=======
# instagram-unfollower-checker
>>>>>>> 65080b82cbd11b6c187acb739f434c9aee9a68db
