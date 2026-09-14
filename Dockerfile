FROM python:3.12-slim
WORKDIR /course
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8888

