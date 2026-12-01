FROM python:3.12-slim
WORKDIR /lab
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py fichas.py dump.csv ./
COPY templates templates
USER 65534
CMD ["flask","--app","app","run","--host=0.0.0.0"]
