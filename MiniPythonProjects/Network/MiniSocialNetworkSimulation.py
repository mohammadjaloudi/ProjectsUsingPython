import re

class User:
    def __init__(self, username, privacy="friends"):
        self.username = username
        self.friends = set()
        self.posts = []
        self.messages = {}
        self.privacy = privacy
    
    def add_friend(self, friend):
        if friend != self.username:
            self.friends.add(friend)
            print(f"{self.username} and {friend} are now friends!")
        else:
            print("You can't add yourself as a friend!")
        
    def post_update(self, update):
        post = {"update": update, "privacy": self.privacy}
        self.posts.append(post)
        print(f"{self.username} posted: {update}")
    
    def send_message(self, recipient, message):
        if recipient.username not in self.messages:
            self.messages[recipient.username] = []
        self.messages[recipient.username].append(message)
        if recipient.username not in recipient.messages:
            recipient.messages[self.username] = []
        recipient.messages[self.username].append(message)
        print(f"{self.username} sent a message to {recipient.username}: {message}")
    
    def view_user_posts(self, viewer_username):
        if not self.posts:
            print(f"{self.username} has no posts.")
        else:
            print(f"{self.username}'s posts:")
            for post in self.posts:
                if post["privacy"] == "public" or viewer_username in self.friends:
                    print(post["update"])
                else:
                    print("This post is private.")
    
    def view_messages(self, sender_username):
        if not self.messages:
            print(f"{self.username} has no messages.")
        else:
            if sender_username in self.messages:
                print(f"Messages from {sender_username}:")
                for message in self.messages[sender_username]:
                    print(f" - {message}")
            else:
                print(f"No messages from {sender_username}.")

class SocialNetwork:
    def __init__(self):
        self.users = {}
    
    def create_profile(self, username):
        if username not in self.users:
            self.users[username] = User(username)
            print(f"{username} has been created.")
        else:
            print(f"{username} already exists.")
    
    def add_friend(self, username, friend):
        if username in self.users and friend in self.users:
            self.users[username].add_friend(friend)
            self.users[friend].add_friend(username)
        else:
            print(f"One or both usernames do not exist.")

    def post_update(self, username, update):
        if username in self.users:
            self.users[username].post_update(update)
        else:
            print(f"{username} does not exist.")
        
    def send_message(self, sender_username, recipient_username, message):
        if sender_username in self.users and recipient_username in self.users:
            self.users[sender_username].send_message(self.users[recipient_username], message)
        else:
            print("One or both usernames do not exist.")

    def view_user_posts(self, username, viewer_username):
        if username in self.users:
            self.users[username].view_user_posts(viewer_username)
        else:
            print(f"{username} does not exist.")

    def view_messages(self, username, sender_username):
        if username in self.users:
            self.users[username].view_messages(sender_username)
        else:
            print(f"{username} does not exist.")

def display_menu():
    print("\n--- Mini Social Network ---")
    print("1. Create Profile")
    print("2. Add Friend")
    print("3. Post Update")
    print("4. Send Message")
    print("5. View User Posts")
    print("6. View Messages")
    print("7. Quit")

def main():
    network = SocialNetwork()
    
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            username = input("Enter username: ").strip()
            network.create_profile(username)
        
        elif choice == "2":
            username = input("Enter your username: ").strip()
            friend = input("Enter friend's username: ").strip()
            network.add_friend(username, friend)
        
        elif choice == "3":
            username = input("Enter your username: ").strip()
            update = input("Enter update: ").strip()
            network.post_update(username, update)
        
        elif choice == "4":
            sender_username = input("Enter sender's username: ").strip()
            recipient_username = input("Enter recipient's username: ").strip()
            message = input("Enter message: ").strip()
            network.send_message(sender_username, recipient_username, message)
        
        elif choice == "5":
            username = input("Enter username: ").strip()
            viewer_username = input("Enter your username: ").strip()
            network.view_user_posts(username, viewer_username)
        
        elif choice == "6":
            username = input("Enter your username: ").strip()
            sender_username = input("Enter sender's username: ").strip()
            network.view_messages(username, sender_username)
        
        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
