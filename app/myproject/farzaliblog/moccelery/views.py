from celery.bin.result import result
from django.http import HttpResponse
from django.shortcuts import render
from .tasks import change
from farzaliblog.celery2 import add

def example(request, name):
    answer = change.delay(name)
    return HttpResponse(f"<p>Задача отправлена, ID: {answer.id}</p>")
def example2(request, name):
    answer = add.delay(name)
    return HttpResponse(f'Ваш запрос принят, ID: {answer.id}, его отправили выполнять на отдельный сервис worker')
