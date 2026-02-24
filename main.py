import subprocess


baseDomain = ""
subDomain = []
comandFlags = ["-sS","","","",]
fullCom = "nmap"
fullDomain = ""
for x in comandFlags:
 fullCom = fullCom + " " + comandFlags[x]
for i in subDomain:
	fullDomain = subDomain[i] + "." + baseDomain
fullCom = fullCom + " " + fullDomain
print(fullCom)
"""
try:
  	result = subprocess.run([fullCom], check=True, capture_output=True, text=True)
  	print("STDOUT:", result.stdout)
  	print("STDERR:", result.stderr)
except subprocess.CalledProcessError as e:
 	print("Command failed with exit code:", e.returncode)
 	print("Error output:", e.stderr)
"""
