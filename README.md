# Python Port Scanner

A beginner-friendly Python project demonstrating TCP port checks using the built-in `socket` module.

## Features
- Checks a selection of common TCP ports.
- Reports whether each port is open or closed.
- Uses socket programming and connection timeouts.
- Restricted to `127.0.0.1` / `localhost` for a safe local demo.

## Requirements
- Python 3.8 or later
- No third-party packages

## Run
Open a terminal in this folder and run:

```bash
python port_scanner.py
```

When prompted, enter `127.0.0.1` or `localhost`.

## Safety
This demo is intentionally restricted to your own computer. Only scan systems and networks you own or have explicit permission to test.

## Learning goals
- Creating TCP sockets
- Using `connect_ex()` to test a connection
- Setting socket timeouts
- Understanding open and closed TCP ports

## License
MIT. See [LICENSE](LICENSE).
