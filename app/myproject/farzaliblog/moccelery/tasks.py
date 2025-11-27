from time import sleep
from farzaliblog.celery import app

@app.task
def change(srt):
    sleep(5)
    return 'Dear ' + srt