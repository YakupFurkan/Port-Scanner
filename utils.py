import socket
from colorama import Fore, Style, init

#Start Colorama
init(autoreset=True)

#Common Ports and Services
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    8080: "HTTP-Proxy",
    8443: "HTTPS-Alt"
}

def get_service_name(port):
    """Returns the service name from the port number"""
    return COMMON_PORTS.get(port, "Unknown")

def validate_ip(ip):
    """Checks if the IP address is valid"""
    try:
        socket.inet_aton(ip)
        return True
    except socket.error:
        return False

def print_banner():
    banner = f"""{Fore.CYAN}╔═══════════════════════════════════════════╗
                            ║     🔍 ADVANCED PORT SCANNER v1.0 🔍     ║
                            ║          Cyber Security Tool              ║
                            ╚═══════════════════════════════════════════╝{Style.RESET_ALL}"""
    print(banner)

def print_success(message):
    """Shows successful messages"""
    print(f"{Fore.GREEN}[+] {message}{Style.RESET_ALL}")

def print_error(message):
    """Shows error messages"""
    print(f"{Fore.RED}[-] {message}{Style.RESET_ALL}")

def print_info(message):
    """Shows info messages"""
    print(f"{Fore.YELLOW}[*] {message}{Style.RESET_ALL}")
