import socket  # For TCP communication with the server

# Server connection details
IP = "127.0.0.1"  # Server IP address
PORT = 1730  # Server port


def send_request(command, username, password):
    """
    Connects to the server and sends a command with username and password.
    Prints the response received from the server.
    """
    # Create a TCP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        # Connect to the server
        sock.connect((IP, PORT))

        # Build the message to send (e.g. "LOGIN alice Pass123")
        message = f"{command} {username} {password}"

        # Send the message as bytes
        sock.send(message.encode())

        # Receive the server's response
        response = sock.recv(1024).decode()

        # Display the server's reply
        print("Server response:", response)


def main():
    """
    Main function that asks the user to choose between SIGNUP and LOGIN,
    collects credentials, and sends the request.
    """
    print("Welcome! Choose: signup / login")
    choice = input("Your choice: ").strip().upper()

    # Validate user choice
    if choice not in ["SIGNUP", "LOGIN"]:
        print("Invalid choice")
        return

    # Ask for username and password
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    # Send the request to the server
    send_request(choice, username, password)


# Start the client program
if __name__ == "__main__":
    main()
