from django.shortcuts import render

def greeting(request):
    my_objects = [
        {'name': 'John', 'age': 25, 'city': 'New York'},
        {'name': 'Jane', 'age': 30, 'city': 'San Francisco'},
        {'name': 'Bob', 'age': 20, 'city': 'Chicago'}
    ]
    context = {'my_objects': my_objects}
    return render(request, 'index.html', context)


from django.shortcuts import render
from .forms import LoginForm
def greeting(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            return render(request,'form-data.html',{
                 'email': form['email'].value
             })
    else:
        form = LoginForm()
    return render(request,'page2.html',{'form':form})
  

from django.shortcuts import render
from .forms import LoginForm
from .models import Customer
def greeting(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cust = Customer()
            cust.email = form.cleaned_data['email']
            cust.password = form.cleaned_data['password']
            cust.save()
            return render(request,'form-data.html',{
                 'message': 'Data saved to db'
            })
    else:
        form = LoginForm()
    return render(request,'page2.html',{'form':form})