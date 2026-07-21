from django.shortcuts import render
from django.http import JsonResponse
from json import JSONEncoder, encoder
from django.views.decorators.csrf import csrf_exempt
from web.models import Expense, Income, Token, User
from datetime import datetime

@csrf_exempt
def submit_income (request):
    """submit an income"""
    #TODO: validate date. user might be fake. token might be fake, amount might be fake ....
    this_token = request.POST['token']
    this_user = User.objects.filter(token__token = this_token).get()
    if 'date' not in request.POST:
        date = datetime.now()
    Income.objects.create(user=this_user, amount=request.POST['amount'], text=request.POST['text'], date=date)
    return JsonResponse({'status': 'ok'},
    encoder=JSONEncoder())

def submit_expense (request):
    """submit an expense"""
    #TODO: validate date. user might be fake. token might be fake, amount might be fake ....
    this_token = request.POST['token']
    this_user = User.objects.filter(token__token = this_token).get()
    if 'date' not in request.POST:
        date = datetime.now()
    Expense.objects.create(user=this_user, amount=request.POST['amount'], text=request.POST['text'], date=date)
    return JsonResponse({'status': 'ok'},
    encoder=JSONEncoder())



