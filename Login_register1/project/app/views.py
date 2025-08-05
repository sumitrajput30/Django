from django.shortcuts import render,redirect

from .models import student
from .models import Query
# from .models import employee
# Create your views here.

def landing(req):
    return render(req,'register.html')

def register(req):
    return render(req,'register.html',{'register':'register'})



def registerdata(req):
    if req.method == 'POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        c=req.POST.get('contact')
        i=req.FILES.get('image')
        d=req.FILES.get('document')
        p=req.POST.get('pass')
        cp=req.POST.get('cpass')
        print(n,e,c,i,d,sep=',')

        data = student.objects.filter(Email=e)


        if data:
            msg='email already exist'
            return render(req,'register.html',{'msg':msg})
        
        else:
            if p==cp:
                student.objects.create(Name=n,Email=e,Contact=c,Image=i,Document=d,Password=p)
                msg='registration successfully'
                # return render(req,'login.html',{'msg':msg})
                return redirect('login')
            else:
                msg='password and cp not same'
                return render(req,'register.html',{'msg':msg,'register': 'register','name':n,'email':e,'contact':c})

        
# def login(req):
#     if req.method == 'POST':
#         e = req.POST.get('email')
#         p = req.POST.get('password')

#         data = student.objects.filter(Email=e)

#         if data:
#             user = student.objects.get(Email=e)
           
#             if user.Password == p:
                
#                 data = {
#                     'name': user.Name,
#                     'id':user.id,
#                     'email': user.Email,
#                     'contact': user.Contact,
#                     'image': str(user.Image),
#                     'document': str(user.Document),
#                     'password': user.Password
#                 }
#                 # return render(req, 'userdash.html', {'data': data})
#                 return redirect('userdash')
#             else:
                
#                 msg = "Password not matched"
#                 return render(req, 'login.html', {'msg': msg, 'email': e})
#         else:
       
#             msg = "Email ID not registered"
#             return render(req, 'register.html', {'msg': msg})
        
    
#     return render(req, 'login.html')
#     # return redirect('userdash')



def login(req):
    if req.method == 'POST':
        e = req.POST.get('email')
        p = req.POST.get('password')

        data = student.objects.filter(Email=e)

        if data:
            user = student.objects.get(Email=e)
           
            if user.Password == p:
                # Store user id in session
                req.session['user_id'] = user.id
                return redirect('userdash', pk=user.id)
            else:
                msg = "Password not matched"
                return render(req, 'login.html', {'msg': msg, 'email': e})
        else:
            msg = "Email ID not registered"
            return render(req, 'register.html', {'msg': msg})

    return render(req, 'login.html')




def userdash(req,pk):
    user = student.objects.get(id=pk)
    user_id = req.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = student.objects.get(id=user_id)
    data = {
        'name': user.Name,
        'id': user.id,
        'email': user.Email,
        'contact': user.Contact,
        'image': user.Image,
        'document': user.Document,
        'password': user.Password
    }
    return render(req, 'userdash.html', {'data': data})




def query(req, pk):
    user = student.objects.get(id=pk)
    msg = None  

    if req.method == 'POST':
        user_query = req.POST.get('query')
        if user_query:
            Query.objects.create(Email=user.Email, Query=user_query)
            msg = " Your query has been submitted successfully!"
        else:
            msg = " Query field cannot be empty."

    data = {
        'name': user.Name,
        'id': user.id,
        'email': user.Email,
        'contact': user.Contact,
        'image': user.Image,
        'document': user.Document,
        'password': user.Password
    }

    return render(req, 'userdash.html', {
        'data': data,
        'query': True,
        'success': msg  
    })





def showquery(req,pk):
    user=student.objects.get(id=pk)
    e=user.Email
    all_query=Query.objects.filter(Email=e)
    data={ 
        'name': user.Name,
        'id': user.id,
        'email': user.Email,
        'contact': user.Contact,
        'image': user.Image,
        'document': user.Document,
        'password': user.Password
    }
    return render(req,'userdash.html',{'data':data,'allquery':all_query,'showquery': True})




def edit(req,pk,pke):
    user=student.objects.get(id=pk)
    data={ 
        'name': user.Name,
        'id':user.id,
        'email': user.Email,
        'contact': user.Contact,
        'image': user.Image,
        'document': user.Document,
        'password': user.Password
    }
 
    olddata=Query.objects.get(id=pke)
    
    if req.method == "POST":
        query_text = req.POST.get('query')
        olddata.Query = query_text
        olddata.save()

    all_query = Query.objects.filter(Email=user.Email)
    return render(req, 'userdash.html', {
        'data': data,
        'olddata': olddata,
        'allquery': all_query,
        'showquery': True
    })




def delete(req,pk,pke):
    delete_query=Query.objects.get(id=pke)
    delete_query.delete()
    
    user=student.objects.get(id=pk)

    data={ 
        'name': user.Name,
        'id':user.id,
        'email': user.Email,
        'contact': user.Contact,
        'image': user.Image,
        'document': user.Document,
        'password': user.Password
    }
    all_query = Query.objects.filter(Email=user.Email)
 
    return render(req,'userdash.html',{'data':data,'allquery':all_query,'showquery': True})



