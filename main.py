import subprocess


baseDomain = ""
subDomain = []
comandFlags = ["-sS","","","",]
fullCom = "nmap"
fullDomain = ""
for x in comandFlags:
 fullCom = fullCom + " " + comandFlags[x]
fullCom = fullCom + fullDomain
for i in subDomain:
	fullDomain = subDomain[i] + "." + baseDomain
	try:
  	  result = subprocess.run([], check=True, capture_output=True, text=True)
  	  print("STDOUT:", result.stdout)
  	  print("STDERR:", result.stderr)
	except subprocess.CalledProcessError as e:
 	   print("Command failed with exit code:", e.returncode)
 	   print("Error output:", e.stderr)
