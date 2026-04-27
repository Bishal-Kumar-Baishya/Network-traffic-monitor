import psutil
import datetime
import time

def get_connection():
    result = psutil.net_connections()
    for sconn in result:
        if sconn.raddr == ():
            print(f"LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: N/A | STATUS: {sconn.status} | PID: {sconn.pid}")
        else:
            print(f"LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: {sconn.raddr.ip}:{sconn.raddr.port} | STATUS: {sconn.status} | PID: {sconn.pid}")
    log_connections(result)

def log_connections(logs):
    with open("network_log.txt", "a") as f:
        for sconn in logs:
            if sconn.raddr == ():
                f.write(f"TIME: {datetime.datetime.now()} | LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: N/A | STATUS: {sconn.status} | PID: {sconn.pid}\n")
            else:
                f.write(f"TIME: {datetime.datetime.now()} | LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: {sconn.raddr.ip}:{sconn.raddr.port} | STATUS: {sconn.status} | PID: {sconn.pid}\n")

def main():
    while True:
        get_connection()
        time.sleep(5)
        

if __name__ == "__main__":
    main()