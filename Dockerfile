# 使用官方 Python 3.12 轻量级镜像
FROM python:3.12-slim

# 在容器内设置工作目录
WORKDIR /app

# 复制依赖文件并安装
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 将整个 gateway_app 源代码包复制到容器中
# 这是我们所有 .py 文件所在的主代码文件夹
COPY ./gateway_app /app/gateway_app

# 定义容器启动命令
# 使用 --reload 参数进行开发，代码修改后服务会自动重启
CMD ["uvicorn", "gateway_app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]