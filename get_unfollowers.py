import json

def generate_unfollower_list():
    print("Parsing Instagram relationship data...")

    try:
        # Load Followers
        with open('followers_1.json', 'r', encoding='utf-8') as f:
            followers_data = json.load(f)
            followers = {
                user['string_list_data'][0]['value']
                for user in followers_data
            }

        # Load Following
        with open('following.json', 'r', encoding='utf-8') as f:
            following_data = json.load(f)
            following = {
                user['title']
                for user in following_data.get('relationships_following', [])
            }

        # Accounts you follow but they don't follow you back
        not_following_back = sorted(following - followers)

        output_file = 'unfollowers_list.txt'

        with open(output_file, 'w', encoding='utf-8') as out:
            out.write(f"Total accounts not following you back: {len(not_following_back)}\n")
            out.write("-" * 45 + "\n")

            for user in not_following_back:
                out.write(user + "\n")

        print(f"Success! Found {len(not_following_back)} accounts not following you back.")
        print(f"Saved to '{output_file}'.")

    except FileNotFoundError as e:
        print(f"Error: Make sure both files are in the same folder. ({e})")

    except KeyError as e:
        print(f"Error: JSON structure problem. Missing key: {e}")

if __name__ == "__main__":
    generate_unfollower_list()