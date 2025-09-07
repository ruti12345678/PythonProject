import socket
import time


SERVER_ADDRESS = '127.0.0.1'
PORT = 54320
FILE_READ_TIMEOUT = 10
FILE_PATH='status2.txt'
def main():
    file_text = [12345, 1, 0]
    with open(FILE_PATH, 'w', newline='\n') as txt:
        for num in file_text:
            txt.write(f'{num}\n')

    while True:
        time.sleep(FILE_READ_TIMEOUT)
        try:
            with open(FILE_PATH, "r") as txt:
                t = txt.readlines()
                message = ' '.join(t)
        except Exception:
            raise Exception('you can must create file before')
        try:
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.connect((SERVER_ADDRESS, PORT))
            client_socket.sendall(message.encode())
        except socket.error as e:
            print(f"Socket error: {e}")
        except Exception as e:
            print(f"Client error: {e}")
        finally:
            client_socket.close()


if __name__ == '__main__':
    main()
