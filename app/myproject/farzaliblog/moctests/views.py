from django.http import HttpResponse
from django.shortcuts import render

def test_1(request):
    return HttpResponse('Success TEST_1')

def test_2(request):
    return HttpResponse('<p>Черная пятница с космическими скидками: открываем неделю специальных предложений в UFO.Hosting</p>')
