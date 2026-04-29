import psutil
import datetime
import time
import argparse

def get_connection():
    result = psutil.net_connections()
    for sconn in result:
        if sconn.raddr != () and sconn.raddr.ip == "127.0.0.1":
            continue
        if sconn.raddr == ():
            print(f"LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: N/A | STATUS: {sconn.status} | PID: {sconn.pid} | Process: {get_process_name(sconn.pid)}")
        else:
            print(f"LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: {sconn.raddr.ip}:{sconn.raddr.port} | STATUS: {sconn.status} | PID: {sconn.pid} | Process: {get_process_name(sconn.pid)}")
    log_connections(result)

def log_connections(logs):
    with open("network_log.txt", "a") as f:
        for sconn in logs:
            if sconn.raddr != () and sconn.raddr.ip == "127.0.0.1":
                continue
            if sconn.raddr == ():
                f.write(f"TIME: {datetime.datetime.now()} | LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: N/A | STATUS: {sconn.status} | PID: {sconn.pid} | Process: {get_process_name(sconn.pid)}\n")
            else:
                f.write(f"TIME: {datetime.datetime.now()} | LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: {sconn.raddr.ip}:{sconn.raddr.port} | STATUS: {sconn.status} | PID: {sconn.pid} | Process: {get_process_name(sconn.pid)}\n")

def get_process_name(pid):
    try:
        prcss =  psutil.Process(pid).name()
        return prcss
    except:
        return "Unknown"

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--interval", type=int, default=5, help="Polling interval in seconds")
    args = parser.parse_args()

    while True:
        get_connection()
        time.sleep(args.interval)
        

if __name__ == "__main__":
    main()