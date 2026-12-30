import socket
from datetime import datetime


def scan_port(target, port):
    """Check whether a TCP port is open on localhost."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.5)
            result = sock.connect_ex((target, port))

        status = "[OPEN]   " if result == 0 else "[CLOSED] "
        print(f"{status}Port {port}")

    except OSError as error:
        print(f"[ERROR] Port {port}: {error}")
        return False

    return True


def main():
    print("=" * 42)
    print("          PYTHON PORT SCANNER")
    print("=" * 42)
    print("Demo mode: scans localhost only.")

    target = input("Enter target (127.0.0.1 or localhost): ").strip()
    if target not in ("127.0.0.1", "localhost"):
        print("For safety, this demo only scans your own computer.")
        return

    ports = [20, 21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 8080]
    print(f"\nScan started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    for port in ports:
        if not scan_port(target, port):
            break

    print("\nScan completed!")


if __name__ == "__main__":
    main()
