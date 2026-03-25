import requests
import socket
import threading
from colorama import Fore, init

init(autoreset=True)

def banner():
    print(Fore.CYAN + """
=====================================
      EMMA RECON SCANNER ULTRA
=====================================
""")

def get_ip_info(ip):
    try:
        res = requests.get(f"http://ip-api.com/json/{ip}", timeout=5).json()

        print(Fore.GREEN + "\n[ IP INFORMATION ]")
        print(f"IP: {ip}")
        print(f"Country: {res.get('country')}")
        print(f"Region: {res.get('regionName')}")
        print(f"City: {res.get('city')}")
        print(f"ZIP: {res.get('zip')}")
        print(f"ISP: {res.get('isp')}")
        print(f"Org: {res.get('org')}")
        print(f"AS: {res.get('as')}")
        print(f"Timezone: {res.get('timezone')}")
        print(f"Lat, Lon: {res.get('lat')}, {res.get('lon')}")

        return res
    except:
        print("IP info error")
        return {}

def reverse_dns(ip):
    try:
        host = socket.gethostbyaddr(ip)
        print(Fore.YELLOW + "\n[ REVERSE DNS ]")
        print("Hostname:", host[0])
        return host[0]
    except:
        print(Fore.YELLOW + "\n[ REVERSE DNS ] Not found")
        return None

def scan_port(ip, port, results):
    try:
        sock = socket.socket()
        sock.settimeout(1)
        result = sock.connect_ex((ip, port))
        if result == 0:
            print(Fore.RED + f"Port {port} -> OPEN")
            results.append(port)
        sock.close()
    except:
        pass

def port_scan(ip):
    print(Fore.MAGENTA + "\n[ PORT SCAN ]")
    ports = [21,22,23,25,53,80,110,139,143,443,445,8080]
    threads = []
    open_ports = []

    for port in ports:
        t = threading.Thread(target=scan_port, args=(ip, port, open_ports))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return open_ports

def check_proxy(ip):
    try:
        res = requests.get(f"http://ip-api.com/json/{ip}").json()

        print(Fore.BLUE + "\n[ SECURITY INFO ]")
        print("Proxy/VPN:", "YES" if res.get("proxy") else "NO")
        print("Hosting:", "YES" if res.get("hosting") else "NO")

    except:
        print("Security check error")

def subdomain_finder(domain):
    print(Fore.CYAN + "\n[ SUBDOMAIN FINDER ]")
    subs = ["www", "mail", "ftp", "admin", "test"]
    found = []

    for sub in subs:
        url = f"{sub}.{domain}"
        try:
            socket.gethostbyname(url)
            print("Found:", url)
            found.append(url)
        except:
            pass

    return found

def admin_finder(domain):
    print(Fore.RED + "\n[ ADMIN PANEL FINDER ]")
    paths = ["admin", "login", "admin/login", "cpanel"]
    found = []

    for path in paths:
        url = f"http://{domain}/{path}"
        try:
            r = requests.get(url, timeout=3)
            if r.status_code == 200:
                print("Found:", url)
                found.append(url)
        except:
            pass

    return found

def save_results(ip, data, ports):
    with open("result.txt", "w") as f:
        f.write(f"IP: {ip}\n")
        f.write(f"Country: {data.get('country')}\n")
        f.write(f"City: {data.get('city')}\n")
        f.write(f"ISP: {data.get('isp')}\n")
        f.write(f"Open Ports: {ports}\n")

    print(Fore.GREEN + "\n[+] Results saved to result.txt")

def main():
    banner()
    target = input("IP yoki domain kiriting: ")

    try:
        ip = socket.gethostbyname(target)
    except:
        print("Invalid target")
        return

    data = get_ip_info(ip)
    reverse_dns(ip)
    check_proxy(ip)
    ports = port_scan(ip)

    if not target.replace(".", "").isdigit():
        subdomain_finder(target)
        admin_finder(target)

    save_results(ip, data, ports)

if __name__ == "__main__":
    main()
