import serial
import time
from Crypto.Cipher import AES

# Key (all-zero, như trong Verilog)
key = b'\x00' * 16

# Plaintext bạn muốn mã hóa (ví dụ all-zero, nhưng có thể thay đổi)
plaintext = b'\x00' * 16  # Sửa lỗi: sử dụng b'\x00' * 16 để có 16 byte zero
# Hoặc nhập plaintext khác, ví dụ: b'This is a test!!'

# Mã hóa plaintext thành ciphertext sử dụng AES-128 ECB
cipher = AES.new(key, AES.MODE_ECB)
ciphertext_bytes = cipher.encrypt(plaintext)

# In ra ciphertext để kiểm tra (dưới dạng hex)
print("Ciphertext (hex):", ciphertext_bytes.hex())

# Cấu hình serial port (thay 'COM3' bằng cổng thực tế của bạn)
port = 'COM6'  # Ví dụ: '/dev/ttyUSB0' trên Linux
baudrate = 115200  # Thay đổi baudrate theo yêu cầu

try:
    # Mở kết nối serial
    ser = serial.Serial(port, baudrate, timeout=1)
    time.sleep(3)  # Đợi kết nối ổn định

    # Gửi từng byte của ciphertext (MSB first, thứ tự byte cao trước)
    for byte in ciphertext_bytes:
        ser.write(bytes([byte]))
        time.sleep(0.01)  # Delay nhỏ giữa các byte

    print("Đã mã hóa và gửi ciphertext thành công qua UART.")

    # Nhận byte phản hồi từ Basys 3
    response = ser.read(1)
    if response:
        if response == b'1':
            print("Match: Yes")
        elif response == b'0':  
            print("Match: No")
        else:
            print("Unexpected response:", response.hex())
    else:
        print("No response received.")

except serial.SerialException as e:
    print(f"Lỗi kết nối: {e}")
    print("Kiểm tra cổng serial và kết nối Basys 3.")
finally:
    if 'ser' in locals() and ser.is_open:
        ser.close()