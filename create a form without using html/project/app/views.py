from django.shortcuts import render
from .forms import RegisterForm
from .models import Student

# Create your views here.

def landing(req):
 
    return render(req,'landing.html')

def register(req):

    if req.method=="POST":
        form= RegisterForm(req.POST, req.FILES)
       
        if form.is_valid():
            # n=req.POST.get('name')
            # e=req.POST.get('email')
            # c=req.POST.get('contact')
            # i=req.POST.get('image')
            # r=req.POST.get('resume')

    # second method
            n=form.cleaned_data.get('name')
            e=form.cleaned_data.get('email')
            c=form.cleaned_data.get('contact')
            i=form.cleaned_data.get('image')
            r=form.cleaned_data.get('resume')
            # print(n,e,c,i,d)
            Student.objects.create(name=n, email=e, contact=c, image=i, resume=r)
           
    context={}
    # form=RegisterForm()
    context['form']=   RegisterForm()
    return render(req,'register.html',context)
    # return render(req,'register.html',{'fm':form})

# def Login(req):
