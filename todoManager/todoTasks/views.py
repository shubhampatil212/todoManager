from django.shortcuts import render
from django.http import HttpResponse

def homePage(requst):
    return HttpResponse("Hello World")