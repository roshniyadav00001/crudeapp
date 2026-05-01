from django.shortcuts import render, redirect
from django.http import JsonResponse
from .forms import  customerform
from .models import customer
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def home(request):
    
  form= customerform()  
  info= customer.objects.filter(userid= request.user.id).values()
  if request.method =="POST":
        
        form= customerform(request.POST, request.FILES)
        if form.is_valid():
          form.save()
          
        return JsonResponse(list(info), safe=False)
            
  context = {'info': info}  
  return render(request, 'crudapp/index.html', context)

@login_required
def edit(request, id):
  data= customer.objects.get(id=id)
  context= {'customer': data}
  
  return render(request, 'crudapp/update.html', context)

def update(request):
    if request.method == "POST":
        customerid = request.POST.get('customerid')

        data = get_object_or_404(customer, id=customerid)

        form = customerform(request.POST, request.FILES, instance=data)

        if form.is_valid():
            form.save()
            return redirect('home')

    return redirect('home')

def deleteData(request, id):
  data= customer.objects.get(id=id)
  data.delete()
  
  return redirect('home')


def signuppage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        print(username)  # debug

        if not username:
            return render(request, 'signup.html', {'msg': 'Username required'})

        if password1 != password2:
            return render(request, 'signup.html', {'msg': 'Passwords do not match'})

        User.objects.create_user(username=username, password=password1)

        return redirect('login')

    return render(request, 'crudapp/signup.html') 


def loginpage(request):
  
    context={}
    if request.method=="POST":
        UN= request.POST.get("username")
        PS= request.POST.get("password")
  
    
        userdata= authenticate(username=UN,  password=PS)
        if userdata is not None:
          login(request, userdata)
          return redirect('home')
        else:
           context={'msg': 'Invalid Username or password'}
    
    return render(request, 'crudapp/login.html', context) 


def logoutuser(request):
  logout(request)
  return redirect('login')