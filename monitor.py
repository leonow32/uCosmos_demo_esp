import sys
import time
import codecs

import msvcrt
import serial


PORT_NAME = sys.argv[1] if len(sys.argv) > 1 else "COM1"
BAUD_RATE = 115200
RECONNECT_DELAY = 0.1

# ANSI sequences for keys that msvcrt reports as two-byte extended keys.
EXTENDED_KEYS = {
    "H": "\x1b[A",  # Up
    "P": "\x1b[B",  # Down
    "K": "\x1b[D",  # Left
    "M": "\x1b[C",  # Right
    "G": "\x1b[H",  # Home
    "O": "\x1b[F",  # End
    "R": "\x1b[2~",  # Insert
    "S": "\x1b[3~",  # Delete
    "I": "\x1b[5~",  # Page Up
    "Q": "\x1b[6~",  # Page Down
    "b": "\x1b[1;5D",  # Ctrl-Left
    "f": "\x1b[1;5C",  # Ctrl-Right
    "\x85": "\x1b[15~",  # F5
    "\x86": "\x1b[17~",  # F6
    "\x87": "\x1b[18~",  # F7
    "\x88": "\x1b[19~",  # F8
    "\x89": "\x1b[20~",  # F9
    "\x8a": "\x1b[21~",  # F10
    "\x8b": "\x1b[23~",  # F11
    "\x8c": "\x1b[24~",  # F12
}

FUNCTION_KEYS = {
    ";": "\x1bOP",  # F1
    "<": "\x1bOQ",  # F2
    "=": "\x1bOR",  # F3
    ">": "\x1bOS",  # F4
}


def read_keyboard(pending_surrogate=None):
    """Return (keep_running, bytes_to_send)."""
    if not msvcrt.kbhit():
        return True, None, pending_surrogate

    char = msvcrt.getwch()

    if char == "\x11":  # CTRL-Q
        return False, None, pending_surrogate

    if pending_surrogate is not None:
        char = pending_surrogate + char
        pending_surrogate = None
    elif 0xD800 <= ord(char) <= 0xDBFF:
        if not msvcrt.kbhit():
            return True, None, char
        low = msvcrt.getwch()
        char += low

    try:
        encoded = char.encode("utf-8")
    except UnicodeEncodeError:
        encoded = char.encode("utf-8", errors="replace")

    if char == "\x00":
        if not msvcrt.kbhit():
            return True, "\x00".encode("ascii"), pending_surrogate
        second = msvcrt.getwch()
        sequence = FUNCTION_KEYS.get(second)
        if sequence is None:
            sequence = "\x1b" + second
        return True, sequence.encode("utf-8"), pending_surrogate

    if char == "\xe0":
        if not msvcrt.kbhit():
            return True, "\x1b".encode("ascii"), pending_surrogate
        second = msvcrt.getwch()
        sequence = EXTENDED_KEYS.get(second, "\x1b[" + second)
        return True, sequence.encode("utf-8"), pending_surrogate

    return True, encoded, pending_surrogate


def print_serial(port, decoder):
    waiting = port.in_waiting
    if waiting <= 0:
        return decoder

    data = port.read(waiting)
    if data:
        text = decoder.decode(data, final=False)
        if text:
            sys.stdout.write(text)
            sys.stdout.flush()
    return decoder


def open_serial(port_name):
    """Open a serial port without activating RTS or DTR."""
    port = serial.Serial()
    port.port = port_name
    port.baudrate = BAUD_RATE
    port.timeout = 0.05
    port.write_timeout = 0.1
    port.rts = False
    port.dtr = False
    port.open()
    return port


def main():
    print(f"\x1B[6m\x1B[93m=== Press CTRL-Q to exit.\x1B[0m")

    running = True
    was_connected = False
    pending_surrogate = None
    serial_decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")

    while running:
        try:
            with open_serial(PORT_NAME) as port:
                print(f"=== Port {PORT_NAME} open")
                was_connected = True
                serial_decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")

                while running:
                    try:
                        serial_decoder = print_serial(port, serial_decoder)
                    except (serial.SerialException, OSError):
                        break

                    running, data, pending_surrogate = read_keyboard(pending_surrogate)
                    if not running:
                        break

                    if data:
                        try:
                            port.write(data)
                        except (serial.SerialException, OSError):
                            break

                    time.sleep(0.005)

        except (serial.SerialException, OSError):
            pass

        if not running:
            break

        if was_connected:
            print(f"=== Port {PORT_NAME} closed")
            was_connected = False

        # This 100 ms reconnect loop also still listens for CTRL-Q.
        deadline = time.monotonic() + RECONNECT_DELAY
        while running and time.monotonic() < deadline:
            running, data, pending_surrogate = read_keyboard(pending_surrogate)
            if data:
                # A key press cannot be sent while the port is disconnected.
                pass
            time.sleep(0.005)

    print("=== End")


if __name__ == "__main__":
    main()
