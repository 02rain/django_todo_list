from datetime import datetime
from django.shortcuts import render, redirect
from .models import List
from .forms import ListForm



# Create your views here.
def home(request):  
    now = datetime.now()
    date_str = now.strftime('%B %d, %Y')

    if request.method == 'POST':
        form = ListForm(request.POST or None)
        if form.is_valid():
            form.save()
        # whether form is valid or not, reload all items
        all_items = List.objects.all()
        context = {
            "date_today": date_str,
            "all_items": all_items,
        }
        return render(request, "home.html", context)

    else:  # GET request
        all_items = List.objects.all()
        context = {
            "date_today": date_str,
            "all_items": all_items,
        }
        return render(request, "home.html", context)

def about(request):  
    context = {'myname' : 'Bob'}
    return render(request, 'about.html', context)

def delete(request, list_id):
    item = List.objects.get(pk=list_id) 
    item.delete()   
    return redirect('home')

def strike(request, list_id): 
    item = List.objects.get(pk=list_id)  
    item.completed = True
    item.save()   
    return redirect('home')

def unstrike(request, list_id): 
    item = List.objects.get(pk=list_id)   
    item.completed = False  
    item.save()
    return redirect('home')