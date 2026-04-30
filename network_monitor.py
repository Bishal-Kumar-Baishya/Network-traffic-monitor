import psutil
import datetime
import time
import argparse
import colorama

colorama.init(autoreset=True)

def get_connection():
    try:
        result = psutil.net_connections()
        for sconn in result:
            if sconn.raddr != () and sconn.raddr.ip == "127.0.0.1":
                continue
            if sconn.raddr == ():
                print(f"LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: N/A | STATUS: {sconn.status} | PID: {sconn.pid} | Process: {get_process_name(sconn.pid)}")

            else:
                print(f"LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: {sconn.raddr.ip}:{sconn.raddr.port} | STATUS: {sconn.status} | PID: {sconn.pid} | Process: {get_process_name(sconn.pid)}")
                
                if is_suspicious(sconn):
                    print(colorama.Style.BRIGHT + colorama.Fore.RED + "[ALERT] Suspicious connection detected!")

        log_connections(result)

    except Exception as e:
        print(f"Error retrieving connections: {e}")
        return


def log_connections(logs):
    with open("network_log.txt", "a") as f:
        for sconn in logs:
            try:
                if sconn.raddr != () and sconn.raddr.ip == "127.0.0.1":
                    continue
                if sconn.raddr == ():
                    f.write(f"TIME: {datetime.datetime.now()} | LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: N/A | STATUS: {sconn.status} | PID: {sconn.pid} | Process: {get_process_name(sconn.pid)}\n")
                else:
                    f.write(f"TIME: {datetime.datetime.now()} | LOCAL: {sconn.laddr.ip}:{sconn.laddr.port} | REMOTE: {sconn.raddr.ip}:{sconn.raddr.port} | STATUS: {sconn.status} | PID: {sconn.pid} | Process: {get_process_name(sconn.pid)}\n")
                    if is_suspicious(sconn):
                        f.write("[ALERT] Suspicious connection detected!\n")
            except Exception as e:
                print(f"Error retrieving connections: {e}")
                continue

def get_process_name(pid):
    try:
        prcss =  psutil.Process(pid).name()
        return prcss
    except:
        return "Unknown"
    
def is_suspicious(sconn):
    safe_ports = [80, 443, 22, 53]
    safe_process = ["chrome.exe", "msedge.exe", "brave.exe"]

    if sconn.status == "ESTABLISHED":
        if (sconn.raddr.port not in safe_ports) or (get_process_name(sconn.pid) not in safe_process):
            return True
        return False

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--interval", type=int, default=5, help="Polling interval in seconds")
    args = parser.parse_args()

    while True:
        get_connection()
        time.sleep(args.interval)
        

if __name__ == "__main__":
    main()