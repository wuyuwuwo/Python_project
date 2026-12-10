import subprocess

js = """
console.log("Hello World");
"""

result = subprocess.run(["node"], input=js, capture_output=True, text=True)
print(result.stdout)

