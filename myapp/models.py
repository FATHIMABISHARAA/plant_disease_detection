from django.db import models

# Create your models here.

class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)

class Department(models.Model):
    department_name=models.CharField(max_length=100)

class Technical_wing(models.Model):
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    pin=models.IntegerField()
    district=models.CharField(max_length=100)
    qualification=models.CharField(max_length=100)
    date_of_birth=models.DateField()
    gender=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.CharField(max_length=100)
    phone=models.BigIntegerField(max_length=10)

class Notification(models.Model):
     date=models.DateField()
     time=models.TimeField()
     notification=models.CharField(max_length=100)
     title=models.CharField(max_length=100)


class Crop(models.Model):
    item=models.CharField(max_length=100)
    availability=models.CharField(max_length=100)
    quantity=models.CharField(max_length=50)
    price=models.IntegerField()
    photo=models.CharField(max_length=300)

class Fertilizers(models.Model):
     CROP=models.ForeignKey(Crop,on_delete=models.CASCADE)
     name=models.CharField(max_length=100)
     type=models.CharField(max_length=100)
     availability=models.CharField(max_length=100)
     usage_details=models.CharField(max_length=100)
     price=models.IntegerField()

class Pesticides(models.Model):
    CROP=models.ForeignKey(Crop, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    type=models.CharField(max_length=100)
    availability=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    price=models.IntegerField()

class Policies(models.Model):
    policy_name=models.CharField(max_length=100)
    date=models.DateField()
    year_of_period=models.IntegerField()
    description=models.CharField(max_length=100)
    upload_file=models.CharField(max_length=100)

class Market_price(models.Model):
    price=models.IntegerField()
    type=models.CharField(max_length=100)

class Application_management(models.Model):
     title=models.CharField(max_length=100)
     date=models.DateField()
     pdf_file=models.CharField(max_length=100)

class Requirements(models.Model):
    date=models.DateField()
    requirements=models.CharField(max_length=100)



class Machineries_Equipments(models.Model):
    item=models.CharField(max_length=100)
    price=models.IntegerField()
    use=models.CharField(max_length=100)
    availability=models.CharField(max_length=100)


class Farmer(models.Model):
  LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
  name=models.CharField(max_length=100)
  place=models.CharField(max_length=100)
  post=models.CharField(max_length=100)
  pin=models.IntegerField()
  district=models.CharField(max_length=100)
  phone=models.IntegerField()
  photo=models.CharField(max_length=300)
  email=models.CharField(max_length=100)
  age=models.IntegerField()


class Feedback(models.Model):
    FARMER = models.ForeignKey(Farmer, on_delete=models.CASCADE, default='')
    date = models.DateField()
    feedback = models.CharField(max_length=100)


class Complaints(models.Model):
    FARMER=models.ForeignKey(Farmer,on_delete=models.CASCADE,default='')
    complaints=models.CharField(max_length=100)
    date=models.DateField()
    status=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)

class Stock(models.Model):
   PESTICIDES=models.ForeignKey(Pesticides,on_delete=models.CASCADE)
   quantity=models.IntegerField()

class Request(models.Model):
   PESTICIDES = models.ForeignKey(Pesticides, on_delete=models.CASCADE,default='')
   date=models.DateField()
   status=models.CharField(max_length=100)
   FARMER = models.ForeignKey(Farmer, on_delete=models.CASCADE,default='')


class Product(models.Model):
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    availability=models.CharField(max_length=100)
    FARMER=models.ForeignKey(Farmer,on_delete=models.CASCADE,default='')


class Product_request(models.Model):
   farmer_id=models.CharField(max_length=100)
   requested_item=models.CharField(max_length=100)
   date=models.DateField()
   status = models.CharField(max_length=100)

class Chat(models.Model):
      FROMID=models.ForeignKey(Login,on_delete=models.CASCADE,related_name="frmid")
      TOID=models.ForeignKey(Login,on_delete=models.CASCADE,related_name="toid")
      date=models.DateField()
      chat=models.CharField(max_length=100)

class Agricultural_officer(models.Model):
    LOGIN=models.ForeignKey(Login, on_delete=models.CASCADE)
    DEPARTMENT=models.ForeignKey(Department, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    pin=models.IntegerField()
    district=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    date_of_birth=models.DateField()
    phone=models.BigIntegerField()
    photo=models.CharField(max_length=300)
    email=models.CharField(max_length=100)
    age=models.CharField(max_length=100)



class Contact_book(models.Model):
    AGRICULTURAL_ID=models.ForeignKey(Agricultural_officer,on_delete=models.CASCADE)
    contact_no=models.IntegerField()


class Doubt(models.Model):
    FROM = models.ForeignKey(Login, on_delete=models.CASCADE, related_name="frm")
    TO = models.ForeignKey(Login, on_delete=models.CASCADE, related_name="to")
    date = models.DateField()
    doubt = models.CharField(max_length=100)


class Latest_trends(models.Model):
    date=models.DateField()
    trends_details=models.CharField(max_length=100)

class Agricultural_department(models.Model):
    department_name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    phone=models.IntegerField()
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)

class Cart(models.Model):
    FARMER = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    PRODUCT= models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity=models.IntegerField()

class Order_Main(models.Model):
    FARMER=models.ForeignKey(Farmer,on_delete=models.CASCADE)
    date=models.DateField()
    amount=models.FloatField(max_length=100)

class Order_Sub(models.Model):
    ORDER_MAIN=models.ForeignKey(Order_Main,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    PRODUCT = models.ForeignKey(Product, on_delete=models.CASCADE)
    status=models.CharField(max_length=50)

