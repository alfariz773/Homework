from django.shortcuts import render
from django import forms

class reg_form(forms.Form):
    username= forms.CharField(min_length=5, max_length=50,)
    email= forms.EmailField()
    password= forms.CharField(min_length=8,max_length=20)
    

def form_view(request):
    message=""
    if request.method == 'POST':
        form= reg_form(request.POST)
    
        if form.is_valid():
            username=form.data['username']
            message= f"Thanks for registering, {username}"
            return render(request, 'out.html', {'message': message})          
    else:
        form = reg_form()

    return render(request, 'color.html', {'form': form,})
        
        
        
       
        
        
        