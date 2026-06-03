FROM python

WORKDIR /app

COPY . /app/

RUN ls -al

RUN pip install -r requirements.txt

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]

