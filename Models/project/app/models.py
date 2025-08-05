from django.db import models

# Create your models here.
# class Aadhar(models.Model):
#     A_no = models.IntegerField()
#     created_by = models.CharField(max_length=50)
#     created_date = models.DateField()


#     class Meta:
#         db_table ="Aadhar"
#         verbose_name_plural='Aadhar'
#         ordering=['A_no']

#     def __str__(self):
#         return str(self.A_no)


   
# class Student(models.Model):
#     name=models.CharField(max_length=50)
#     email=models.EmailField()
#     contact=models.IntegerField()
#     A_no =models.OneToOneField(Aadhar,on_delete=models.PROTECT , related_name="Student_info")


# One to many

# class Department(models.Model):
#     d_name= models.CharField(max_length=50)
#     email = models.EmailField(unique=True)
#     contact =models.IntegerField()


#     def __str__(self):
#         return str()




# many to many

# from app.models import fuel as f
# from app.models import   vehical as v

class fuel(models.Model):
    fuel_name= models.CharField(max_length=50, unique=True)
    class Meta:
        db_table ="fuel_name"
        verbose_name_plural='fuel_name'
        ordering=['fuel_name']

    def __str__(self):
        return str(self.fuel_name)

class vehical(models.Model):
    v_name= models.CharField(max_length=50, unique=True)
    fuel_name= models.ManyToManyField(fuel, related_name='vehical')

