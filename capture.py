"""Capture framed JPEGs from a serial device."""
from datetime import datetime
from pathlib import Path
import argparse
import serial


def read_frame(port):
    if not port.read_until(b"STARTIMG").endswith(b"STARTIMG"):
        return None
    header = port.read(4)
    if len(header) != 4:
        raise ValueError("Incomplete image length")
    length = int.from_bytes(header, "little")
    if not 0 < length <= 16 * 1024 * 1024:
        raise ValueError("Invalid image length")
    payload = port.read(length)
    if len(payload) != length or port.read(6) != b"ENDIMG":
        raise ValueError("Incomplete image or missing trailer")
    return payload


def capture_image(serial_port, baudrate, preview=False):
    folder = Path("Dataset")
    folder.mkdir(exist_ok=True)
    if preview:
        import cv2
        import numpy as np
    try:
        with serial.Serial(serial_port, baudrate, timeout=10) as port:
            while True:
                payload = read_frame(port)
                if payload is None:
                    continue
                if preview:
                    image = cv2.imdecode(np.frombuffer(payload, np.uint8), cv2.IMREAD_COLOR)
                    if image is None:
                        continue
                    cv2.imshow("Real-time Image", image)
                    if cv2.waitKey(1) & 0xff == ord("q"):
                        break
                stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                path = folder / f"captured_image_{stamp}.jpg"
                path.write_bytes(payload)
                print(path)
    except KeyboardInterrupt:
        pass
    finally:
        if preview:
            cv2.destroyAllWindows()


def main(preview=False):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", required=True)
    parser.add_argument("--baud", type=int, default=115200)
    args = parser.parse_args()
    capture_image(args.port, args.baud, preview)


if __name__ == "__main__":
    main()
