# Instagram Unfollower Checker

A simple Python workflow to find Instagram accounts that you follow but do not follow you back.

This project uses Instagram data export files, compares followers and following lists, and generates a text file containing accounts that are not following back.

## Important Privacy Note

Do **not** upload your Instagram export files to GitHub.

These files may contain private account data:

```text
followers_1.json
following.json
unfollowers_list.txt
```

They are ignored using `.gitignore`.

## How to Use

### Step 1: Export Instagram Data

Download your Instagram followers and following data from Instagram Account Center.

You need these files:

```text
followers_1.json
following.json
```

Place them in the same folder as the Python scripts.

### Step 2: Generate Unfollowers List

Run:

```bash
python get_unfollowers.py
```

This will create:

```text
unfollowers_list.txt
```

### Step 3: Open Profiles in Batches

Run:

```bash
python automation_script.py
```

You can edit these values inside `automation_script.py`:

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

It does not automatically click unfollow buttons. It only opens profile pages in browser tabs so the user can manually review accounts.

