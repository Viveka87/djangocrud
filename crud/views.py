from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Register
from django.core.paginator import Paginator

# Create your views here.
def index(request):
    all_data = Register.objects.all().order_by('-id')
    paginator = Paginator(all_data, 5) 
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # --- DEBUG LINES ---
    # print(f"Total Students: {all_data.count()}")
    # print(f"Total Pages: {page_obj.paginator.num_pages}")
    # -------------------

    return render(request, 'crud/view.html', {'stud_list': page_obj})

def add_stud(request):
     if request.method=='POST':
        name=request.POST.get('name')
        gender=request.POST.get('gender')
        dob=request.POST.get('dob')
        email=request.POST.get('email')
        phone_no=request.POST.get('phone_no')
        city=request.POST.get('city')
        desc=request.POST.get('desc')
        doc=request.FILES.get('doc')
        photo=request.FILES.get('photo')

        new_entry=Register(
            name=name,
            gender=gender,
            dob=dob,
            email=email,
            phone_number=phone_no,
            city=city,
            description=desc,
            resume=doc,
            photo=photo,
        )
        new_entry.save()
        return redirect('index')
  
     return render(request, 'crud/index.html') 

def delete(request,id):
    data=get_object_or_404(Register,id=id)   
    data.delete()  
    return redirect('index')

def edit(request,id):
    data=get_object_or_404(Register,id=id)

    if request.method=='POST':
        data.name=request.POST.get('name')
        data.gender=request.POST.get('gender')
        data.email=request.POST.get('email')
        data.dob=request.POST.get('dob')
        data.phone_number=request.POST.get('phone_no')
        data.city=request.POST.get('city')
        data.description=request.POST.get('desc')

        if request.FILES.get('resume'):
         data.resume=request.FILES.get('resume')
        if request.FILES.get('photo'): 
         data.photo=request.FILES.get('photo')

        data.save()
        return redirect('index') 
    return render(request,'crud/edit.html',{'data':data})


            


