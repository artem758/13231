import os
import signal
import sys
import termios
import tty


def enable_raw_mode(fd):
    old_settings = termios.tcgetattr(fd)
    tty.setraw(fd)
    return old_settings


def disable_raw_mode(fd, old_settings):
    termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def handle_input():
    fd = sys.stdin.fileno()
    old_settings = enable_raw_mode(fd)

    try:
        while True:
            ch = os.read(fd, 1)
            if ch == b'\x03':  # Ctrl+C
                raise KeyboardInterrupt
            elif ch == b'\x1b':  # ESC
                print("Выход из программы")
                break
            else:
                print(f"Ввод: {ch.decode(errors='ignore')}")
    finally:
        disable_raw_mode(fd, old_settings)


def signal_handler(sig, frame):
    print("\nПрерывание по сигналу")
    sys.exit(0)


if __name__ == "__main__":
    signal.signal(signal.SIGINT, signal_handler)
    handle_input()
