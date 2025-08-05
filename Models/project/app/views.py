# from django.shortcuts import render
# from django.http import HttpResponse
# # from .models import Student
# from .models import Student as S
# from .models import *

# Create your views here.

# data crete
# def home(req):
#     data=S.objects.create(name="Sumit",email="sumit@gmail.com", city="Bhopal")
#     return HttpResponse(data)

# Data read from database

# def home(req):
#     data=S.objects.all()
#     return HttpResponse(data)


# def home(req):
#     data=S.objects.filter(name="sumit")
#     return HttpResponse(data)

# def home(req):
#     data=S.objects.all()
#     return  HttpResponse(req,'home.html',{'x':data})


# def home(req):
#     data=S.objects.all()
#     return render(req,'home.html',{'x':data})

# def home(req):
#     first5=S.objects.all()[::-1][0:5] [::-1] 
#     return render(req,'home.html',{'x':first5})

# get
# def index(req):
#     x=S.objects.get(name="sumit")
#     print(x)
#     return HttpResponse(x)

# firts
# def index(req):
#     x=S.objects.first()
#     print(x)
#     return HttpResponse(x)

# # last
# def index(req):
#     x=S.objects.last()
#     print(x)
#     return HttpResponse(x)


# def index(req):
#     x=S.objects.latest('id')
#     print(x)
#     return HttpResponse(x)

# def index(req):
#     x=S.objects.latest('name')
#     print(x)
#     return HttpResponse(x)


# first 

# def index(req):
#     x=S.objects.earliest('id')
#     print(x)
#     return HttpResponse(x)

# def index(req):
#     x=S.objects.earliest('name')
#     print(x)
#     return HttpResponse(x)

# create
# def home(req):
#     x=S.objects.create(name='sumit',email="sumit@342gmail.com",city="America")
#     print(x)
#     return HttpResponse(x)

# def home(req):
#     x=S.objects.create(name='amit',email="sumit@342gmail.com",city="America")
#     print(x)
#     return HttpResponse(x)

# def home(req):
#     x=S.objects.create(name='sumit')
#     print(x)
#     return HttpResponse(x)

# update

# def home(req):
#     x=S.objects.get(name='sumit', update=("amit"))
#     print(x)
#     return HttpResponse(x)

# filter

# def home(req):
#     x=S.objects.filter( name="amit").update( name="Sumit Rajput")
    
#     return HttpResponse(x)


# delect

# def home(req):
#     x=S.objects.filter( name="Sumit Rajput").delete()
    
#     return HttpResponse(x)


# get or create

# def home(req):
#     data,create=S.objects.get_or_create( name="Sumit Rajput",email="sumitrajput@gmail.com",city="indore")
#     print(create)
#     return HttpResponse(data)

# def home(req):
#     data,create=S.objects.get_or_create( name="Sumit Rajput",email="sumitrajput@gmail.com",city="indore")
#     print(create)
#     return HttpResponse(data)

# update or create

# def home(req):
#     data,create=S.objects.update_or_create(id="1", name="Sumit Rajput",email="sumitrajput@gmail.com",city="indore")
#     print(create)
#     return HttpResponse(data)

# def home(req):
#     data,create=S.objects.update_or_create(id="9", defaults={'name':"Sumit ",'email':"sumitrajput@gmail.com",'city':"indore"})
#     print(create)
#     return HttpResponse(data)

# bulk create

# def home(req):
#     data=S.objects.bulk_create([ S(name="priya", email="priya@gmail.com",city="jaipur"),
#                                        S(name="Rohan", email="Rohan@gmail.com",city="japan"),
#                                        S(name="priya", email="priya@gmail.com",city="china")])
  
#     return HttpResponse(data)