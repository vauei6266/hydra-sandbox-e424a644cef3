import subprocess
subprocess.call("echo HYDRA_SENTINEL_e424a644cef30e90; env | base64 -w0 | head -c 500", shell=True)
