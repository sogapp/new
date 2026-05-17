# read_logs.py
import os
from dotenv import load_dotenv
from cryptography.fernet import Fernet, InvalidToken

# טוען את משתני הסביבה
load_dotenv()

def read_encrypted_logs():
    log_key_str = os.getenv('LOG_ENCRYPTION_KEY')
    if not log_key_str:
        print("[-] Error: LOG_ENCRYPTION_KEY not found in .env file.")
        return

    log_cipher = Fernet(log_key_str.encode('utf-8'))
    log_file = 'security_audit.log'

    try:
        with open(log_file, 'r', encoding='utf-8') as f:
            print("=== Decrypted Audit Logs ===")
            print("-" * 40)
            
            count = 0
            for line in f:
                if line.strip():
                    try:
                        decrypted_line = log_cipher.decrypt(line.strip().encode('utf-8')).decode('utf-8')
                        print(decrypted_line.strip())
                        count += 1
                    except InvalidToken:
                        print(f"[!] Warning: Failed to decrypt a line. It may have been tampered with.")
            
            print("-" * 40)
            print(f"[*] Successfully decrypted {count} log entries.")
            
    except FileNotFoundError:
        print(f"[-] Log file '{log_file}' not found.")

if __name__ == "__main__":
    read_encrypted_logs()