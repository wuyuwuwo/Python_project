import subprocess

result = subprocess.run(
    ["node", "a.js"],
    capture_output=True,
    text=True
)
print(result.stdout)
print(result.stderr)
