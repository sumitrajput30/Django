from django.shortcuts import render
from .models import student

# Create your views here.

def landing(req):
    return render(req,'landing.html')

def register(req):
    return render(req,'landing.html', {'register':'register'})

def registerdata(req):
    # print("hello ......")
    # print(req.method)
    # print(req.POST)
    # print(req.FILES)
    if req.method =='POST':
        n=req.POST.get('Name')
        e=req.POST.get('Email')
        c=req.POST.get('Contact')
        i=req.FILES.get('Image')
        d=req.FILES.get('Document')
        p=req.FILES.get('password')
        cp=req.FILES.get('confirm_password')
        print(n,e,c,i,d,p,cp, sep=',')

        # student.objects.create( Name=n, Email=e, Contact=c, Image=i, Document=d)
        # msg="registration data saved"
        # return render(req, 'landing.html', {'msg':msg})

        data = student.objects.filter(Email=e)


        if data:
            msg="Email already Exist"
            return render(req,'landing.html.html',{'msg':msg})
        else:
            if p==cp:
                student.objects.create( Name=n, Email=e, Contact=c, Image=i, Document=d, password=p, confirm_password=cp)
                msg="Registraction is completed"
                return render(req, 'register.html',{'msg':msg})
            else:
                msg="password does not match"
                return render(req, 'landing.html',{'msg': msg ,'Name':n, 'Email':e, 'Contact':c, 'Image':i, 'Document':d, 'password':p,'confirm_password':cp})
        


