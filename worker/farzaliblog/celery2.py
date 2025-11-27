from time import sleep
from celery import Celery

app = Celery('worker', broker='redis://redis:6379/0')

@app.task
def add(str):
    sleep(2)
    return f'{str} - направлено в worker'

