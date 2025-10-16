import paramiko
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()   

def check_service_status(host, username, password, service_name, port=22, timeout=30):
    #SSH client
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        # Connect with optional port and timeout
        ssh.connect(host, port=port, username=username, password=password, timeout=timeout)
        
        # Execute command to check service status
        stdin, stdout, stderr = ssh.exec_command(f'systemctl is-active {service_name}')
        status = stdout.read().decode().strip()

        if status == 'active':
            return f'Service {service_name} is running.'
        else:
            return f'Service {service_name} is not running. Status: {status}'
    except Exception as e:
        print(f'Error checking service status: {e}')
        return 'Error occurred while checking service status.'
    finally:
        ssh.close()


if __name__ == "__main__":
    # Get values from environment variables
    host = os.getenv('SERVER_HOST')
    username = os.getenv('SERVER_USERNAME')
    password = os.getenv('SERVER_PASSWORD')
    service_name = os.getenv('SERVICE_NAME')
    port = int(os.getenv('SSH_PORT', 22))  # Default to 22 if not set
    timeout = int(os.getenv('CONNECTION_TIMEOUT', 30))  # Default to 30 if not set

    # Check if all required environment variables are set
    if not all([host, username, password, service_name]):
        print("Error: Missing required environment variables.")
        print("Please ensure SERVER_HOST, SERVER_USERNAME, SERVER_PASSWORD, and SERVICE_NAME are set in your .env file.")
        exit(1)

    result = check_service_status(host, username, password, service_name, port, timeout)
    print(result)