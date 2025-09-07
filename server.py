import socket
import sqlite3
from contextlib import closing
from datetime import datetime
SERVER_ADDRESS = '127.0.0.1'
PORT = 54320
WS_PATH = 'data.sqlite3'


def main():

    try:
        ws_connection = sqlite3.connect(WS_PATH)
        with closing(ws_connection):
            ws_connection.execute('''CREATE TABLE IF NOT EXISTS station_status (
                                    station_id INT,
                                    last_date TEXT,
                                    alarm1 INT,
                                    alarm2 INT,
                                    PRIMARY KEY(station_id) );
                                    ''')
    except sqlite3.OperationalError as e:
            print(f"SQLite error: {e}")

    try:
        server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((SERVER_ADDRESS, PORT))
        server_socket.listen(9)

    except OSError as e:
        print(f'"error": {e}')

    while True:
        try:
            try:
                client_socket, client_add = server_socket.accept()
                print(client_add)
            except socket.error as e:
                print(f'error during accept : {e}')
                break

            last_date = datetime.now().strftime(' %Y-%d-%m,  %H:%M, ')
            print(last_date)

            try:
                data_rec = client_socket.recv(1024)
            except socket.error as e:
                print(f"error in recving data : {e}")
                continue
            finally:
                client_socket.close()

            try:
                data=data_rec.decode()
                print(data)
            except UnicodeDecodeError:
                print('data is not encoded correctly')
                continue


            try:
                station_num, alarm1, alarm2 = data.split(' ')
            except ValueError:
                print('not enough values to unpack you must be 3 values ')
                continue


            try:
                station_num=int(station_num)
                alarm1=int(alarm1)
                alarm2=int(alarm2)
            except ValueError:
                print("one of values is not integer, message discarded")
                continue


            try:
                ws_connection = sqlite3.connect(WS_PATH)
                with ws_connection:
                    ws_connection.execute('''
                         INSERT OR REPLACE INTO station_status
                         VALUES(?,?,?,?);''', (station_num, last_date, alarm1, alarm2))
            except sqlite3.Error as e:
                print(f"SQLite err: {e}")
            finally:
                ws_connection.close()

        except KeyboardInterrupt:
            print('keyboard interrupt ignored')
            break


if __name__ == '__main__':
    main()
