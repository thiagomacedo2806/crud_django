from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def painel(request):
    return render(request, 'painel/painel.html')

# Create your views here.