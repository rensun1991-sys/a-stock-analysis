import subprocess
import time

# 启动streamlit应用
process = subprocess.Popen(
    ['streamlit', 'run', 'app.py'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# 等待提示输入邮箱
time.sleep(2)

# 输入空邮箱并按回车
process.stdin.write('\n')
process.stdin.flush()

# 读取输出
while True:
    output = process.stdout.readline()
    if output == '' and process.poll() is not None:
        break
    if output:
        print(output.strip())

process.wait()