import requests
import random
import threading
import time

class TxAdminClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.commands = [
            "start",
            "stop",
            "restart",
            "status",
            "refresh"
        ]

    def send_command(self, command):
        url = f"{self.base_url}/{command}"
        try:
            response = requests.post(url)
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": "Failed to execute command", "status_code": response.status_code}
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}

    def send_random_command(self):
        command = random.choice(self.commands)
        return self.send_command(command), command

def execute_test(client, thread_id):
    while True:
        response, command = client.send_random_command()
        print(f"[Thread-{thread_id}] Command: {command}")
        print(f"[Thread-{thread_id}] Response: {response}")
        time.sleep(2)  # Delay added for ethical testing

if __name__ == "__main__":
    base_url = input("Enter the TxAdmin panel URL: ")
    num_threads = int(input("Enter the number of threads: "))

    # Validate the base URL
    if not base_url.startswith("http://") and not base_url.startswith("https://"):
        print("Invalid URL. Ensure it starts with http:// or https://")
        exit(1)

    client = TxAdminClient(base_url)

    threads = []

    for i in range(num_threads):
        thread = threading.Thread(target=execute_test, args=(client, i + 1))
        thread.daemon = True  # Ensure threads close with the main program
        thread.start()
        threads.append(thread)

    # Keep the main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nTest stopped by user.")