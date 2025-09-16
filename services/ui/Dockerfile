FROM python:3.10.7-slim

WORKDIR /usr/src/myapp

COPY requirements.txt .

RUN apt-get update && apt-get install -y git

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5005

ENV DB_URL=bigquery://vertical-theory-413015/assignment
ENV GATEWAY_URL=https://gateway-6p6grkz3nq-uc.a.run.app

CMD ["python3","app.py"]