from datetime import datetime

from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

# Create your views here.
from myapp.models import *


def login(request):
    return render(request,"loginindex.html")

def login_post(request):
    username=request.POST['textfield']
    password=request.POST['textfield2']
    b=Login.objects.get(username=username, password=password)
    request.session["lid"]=b.id
    if b.type == 'admin':
        return HttpResponse('''<script>alert("successfully login");window.location='/myapp/add_adminhome/'</script>''')
    elif b.type == 'agriculture_officer':
        return HttpResponse('''<script>alert("successfully login");window.location='/myapp/add_home/'</script>''')
    else:
        return HttpResponse('''<script>alert("invalid username and password");window.location='/myapp/login/'</script>''')



def add_contactbook(request):
    res=Agricultural_officer.objects.all()
    return render(request,"admin/ADD CONT BOOK 33.html",{'data':res})

def add_contactbook_post(request):
    name=request.POST['textfield']
    contact_no=request.POST['textfield2']

    obj=Contact_book()
    obj.AGRICULTURAL_ID=Agricultural_officer.objects.get(id=name)
    obj.contact_no=contact_no
    obj.save()
    return HttpResponse('''<script>alert("Added Successfull");window.location='/myapp/add_contactbook/'</script>''')


def add_marketprice(request):
    res=Market_price.objects.all()
    return render(request,"admin/ADD MARKET PR 24.html",{'data':res})

def add_marketprice_post(request):
    price=request.POST['textfield']
    type=request.POST['textfield2']

    obj= Market_price()
    obj.price=price
    obj.type=type
    obj.save()
    return HttpResponse('''<script>alert('market price added successfully');window.location='/myapp/ add_marketprice_post/'</script>''')

def add_machine(request):
    res= Machineries_Equipments.objects.all()
    return render(request,"admin/ADD MECHINE 31.html",{'data':res})
def add_machine_post(request):
    item=request.POST['textfield']
    price=request.POST['textfield2']
    use=request.POST['textfield3']
    availability=request.POST['textfield4']

    obj= Machineries_Equipments()
    obj.item=item
    obj.price=price
    obj.use=use
    obj.availability=availability
    obj.save()
    return HttpResponse('''<script>alert('machine added successfully');window.location='/myapp/add_machine/'</script>''')

def add_newgovrnmntpolicy(request):
    res=Policies.objects.all()
    return render(request,"admin/ADD NEW GOV POLICY 21.html",{'data':res})

def add_newgovrnmntpolicy_post(request):
    policy_name=request.POST['textfield']
    yearof_periods=request.POST['textfield2']
    description=request.POST['textarea']
    fileupload=request.FILES['fileField']
    fs = FileSystemStorage()
    import datetime
    date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".pdf"
    fs.save(date, fileupload)
    path = fs.url(date)


    obj=Policies()
    obj.policy_name=policy_name
    obj.year_of_period=yearof_periods
    obj.description=description
    obj.upload_file=path
    obj.date=datetime.datetime.now().date()
    obj.save()
    return HttpResponse('''<script>alert('gov policies added successfully');window.location='/myapp/add_newgovrnmntpolicy/'</script>''')

def add_reqfn(request):
    res=Request.objects.all()
    return render(request,"admin/ADD REQ FN 27.html",{'data':res})

def  add_reqfn_post(request):
    requirements=request.POST['textfield']

    obj= Request()
    obj.requirements=requirements
    obj.save()
    return HttpResponse('''<script>alert('reqfn added successfully');window.location='/myapp/add_reqfn/'</script>''')

def add_cropmngmnt(request):
    res=Crop.objects.all()
    return render(request,"admin/ADDCROPMANGE 12.html",{'data':res})

def  add_cropmngmnt_post(request):
     item=request.POST['textfield']
     availability=request.POST['textfield2']
     price=request.POST['textfield3']
     quantity=request.POST['textfield4']
     photo=request.FILES['fileField']
     fs = FileSystemStorage()
     import datetime
     date = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
     fs.save(date, photo)
     path = fs.url(date)

     obj=Crop()
     obj.item=item
     obj.availability=availability
     obj.price=price
     obj.quantity=quantity
     obj.photo=path
     obj.save()
     return HttpResponse('''<script>alert('crop added successfully');window.location='/myapp/add_cropmngmnt/'</script>''')

def add_fertilizersmngmnt(request):
    res=Crop.objects.all()
    return render(request,"admin/ADDFERTILISER MANGE15.html",{'data':res})

def add_fertilizersmngmnt_post(request):
    name=request.POST['textfield']
    type=request.POST['textfield2']
    price=request.POST['textfield3']
    availability=request.POST['textfield4']
    description=request.POST['textfield5']
    Crop=request.POST['Crop']

    obj=Fertilizers()
    obj.name=name
    obj.type=type
    obj.price=price
    obj.availability=availability
    obj.usage_details=description
    obj.CROP_id=Crop
    obj.save()
    return HttpResponse(
        '''<script>alert('Added successfully');window.location='/myapp/add_fertilizersmngmnt/'</script>''')


def add_genrlnotfctn(request):

    return render(request,"admin/ADDGENNOTIFN 8.html")

def add_genrlntfctn_post(request):
    title=request.POST['textfield']
    notification=request.POST['textfield2']

    obj=Notification()
    import datetime
    obj.date=datetime.datetime.now().date()
    obj.time=datetime.datetime.now().time()
    obj.title=title
    obj.notification=notification
    obj.save()
    return HttpResponse('''<script>alert('added successfully');window.location='/myapp/add_adminhome/'</script>''')


def add_pestimngmnt(request):
    res=Crop.objects.all()
    return render(request,"admin/ADDPESTIMANGE 18.html",{'data':res})

def add_pestimngmnt_post(request):
    name=request.POST['textfield']
    price=request.POST['textfield3']
    type=request.POST['textfield2']
    availability=request.POST['textfield4']
    description=request.POST['textfield5']
    Crop=request.POST['Crop']

    obj=Pesticides()
    obj.name=name
    obj.price=price
    obj.type=type
    obj.availability=availability
    obj.description=description
    obj.CROP_id=Crop
    obj.save()

    return HttpResponse('''<script>alert('added successfully');window.location='/myapp/add_adminhome/'</script>''')

def add_techwing(request):
    res=Technical_wing.objects.all()
    return render(request,"admin/ADDTECWING 5.html",{'data':res})

def add_techwing_post(request):
    name=request.POST['textfield']
    place=request.POST['textfield2']
    post=request.POST['textfield3']
    pin=request.POST['textfield4']
    district=request.POST['textfield5']
    qualification=request.POST['textfield6']
    date_of_birth=request.POST['textfield7']
    gender=request.POST['RadioGroup1']
    age=request.POST['textfield9']
    email=request.POST['textfield10']
    phone=request.POST['textfield11']

    lobj=Login()
    lobj.username=email
    lobj.password=phone
    lobj.type='technical wing'
    lobj.save()


    obj=Technical_wing()
    obj.name=name
    obj.place=place
    obj.post=post
    obj.pin=pin
    obj.district=district
    obj.qualification=qualification
    obj.date_of_birth=date_of_birth
    obj.gender=gender
    obj.age=age
    obj.email=email
    obj.phone=phone
    obj.LOGIN=lobj
    obj.save()
    return HttpResponse('''<script>alert('technical wing added successfully');window.location='/myapp/add_techwing/'</script>''')




def add_latesttrend_post(request):
    trends_details=request.POST['trend']

    obj=Latest_trends()
    import datetime
    obj.date=datetime.datetime.now().date()
    obj.trends_details=trends_details
    obj.save()
    return JsonResponse({"status":"ok"})

def add_depadd(request):
    return render(request,"admin/depadd 2.html")


def add_depadd_post(request):
    departmentname=request.POST['textfield']
    obj=Department()
    obj.department_name=departmentname
    obj.save()
    return HttpResponse('''<script>alert('Department Add Successfully');window.location='/myapp/add_depadd/'</script>''')

def add_editpestimng(request,id):
    res=Pesticides.objects.get(id=id)
    res2=Crop.objects.all()
    return render(request,"admin/EDIT PESTIMANGE 20.html",{"data":res,"data2":res2})

def add_editpestimng_post(request):
    name=request.POST['textfield']
    price=request.POST['textfield3']
    type=request.POST['textfield2']
    availability=request.POST['textfield4']
    description=request.POST['textfield5']
    Crop=request.POST['Crop']
    id=request.POST['id']


    obj = Pesticides.objects.get(id=id)
    obj.name = name
    obj.price = price
    obj.type = type
    obj.availability = availability
    obj.description = description
    obj.CROP_id = Crop
    obj.save()
    return HttpResponse('''<script>alert('Updated Successfully');window.location='/myapp/add_viewpestimanage/'</script>''')


def add_editcropmng(request,id):
    res=Crop.objects.get(id=id)
    return render(request,"admin/EDITCROPMANGE 14.html",{"data":res})

def add_editcropmng_post(request):
    item=request.POST['textfield']
    availability=request.POST['textfield2']
    price=request.POST['textfield3']
    quantity=request.POST['textfield4']

    id=request.POST['id']


    if 'fileField' in request.FILES:
        photo = request.FILES['fileField']
        fs = FileSystemStorage()
        import datetime
        date = datetime.datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
        fs.save(date, photo)
        path = fs.url(date)
        obj = Crop.objects.get(id=id)
        obj.item = item
        obj.availability = availability
        obj.price = price
        obj.quantity = quantity
        obj.photo = path
        obj.save()

    obj = Crop.objects.get(id=id)
    obj.item = item
    obj.availability = availability
    obj.price = price
    obj.quantity = quantity
    obj.save()
    return HttpResponse('''<script>alert('Edited successfully');window.location='/myapp/add_viewcrop/'</script>''')


def add_editdep(request,id):
    res=Department.objects.get(id=id)
    return render(request,"admin/EDITDEP 4.html",{"data":res})

def add_editdep_post(request):
    department_name=request.POST['textfield']
    id=request.POST['id']

    obj = Department.objects.get(id=id)
    obj.department_name =department_name
    obj.save()
    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/add_viewdep/'</script>''')

def add_editgennotfcn(request,id):
    res=Notification.objects.get(id=id)
    return render(request,"admin/EDITGENNTFCN 9.html",{"data":res})

def add_editgennotfcn_post(request):
    title=request.POST['textfield']
    notification=request.POST['textfield2']
    id=request.POST['id']


    obj = Notification.objects.get(id=id)
    import datetime
    obj.date = datetime.datetime.now().date()
    obj.time = datetime.datetime.now().time()
    obj.title = title
    obj.notification = notification
    obj.save()
    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/add_viewgennotfic/'</script>''')


def add_updatecntctbook(request,id):
    res=Contact_book.objects.get(id=id)
    res2=Agricultural_officer.objects.all()
    return render(request,"admin/UPDATE CONT BOOK 35.html",{"data":res,"data2":res2})

def add_updatecntctbook_post(request):
    name=request.POST['textfield']
    contactno=request.POST['textfield2']
    id=request.POST['id']

    obj=Contact_book.objects.get(id=id)
    obj.AGRICULTURAL_ID=Agricultural_officer.objects.get(id=name)
    obj.contact_no=contactno
    obj.save()
    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/add_viewconctbook/'</script>''')

def add_upddatemrktprice(request,id):
    res=Market_price.objects.get(id=id)
    return render(request,"admin/UPDATE MARKET PR 26.html",{"data":res})

def add_updatemrktprice_post(request):
    price=request.POST['textfield']
    type=request.POST['textfield2']
    id=request.POST['id']

    obj= Market_price.objects.get(id=id)
    obj.price=price
    obj.type=type
    obj.save()
    return HttpResponse("ok")

def add_updatemachine(request,id):
    res=Machineries_Equipments.objects.get(id=id)
    return render(request,"admin/UPDATE MECHINE 33.html",{"data":res})

def add_updatemachine_post(request):
    item=request.POST['textfield']
    price=request.POST['textfield2']
    use=request.POST['textfield3']
    availability=request.POST['textfield4']
    id=request.POST['id']

    obj = Machineries_Equipments.objects.get(id=id)
    obj.item = item
    obj.price = price
    obj.use = use
    obj.availability = availability
    obj.save()
    return HttpResponse("ok")


def add_updatenewgvrnmtpolicy(request,id):
    res=Policies.objects.get(id=id)
    return render(request,"admin/UPDATE NEW GOV POLICY 23.html",{"data":res})

def add_updatenewgvrnmtpolicy_post(request):
    policyname=request.POST['textfield']
    yearof_periods=request.POST['textfield2']
    description=request.POST['textarea']

    id=request.POST['id']


    obj = Policies.objects.get(id=id)
    if 'fileField' in request.FILES:
        fileupload = request.FILES['fileField']
        fs = FileSystemStorage()
        import datetime
        date = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ".pdf"
        fs.save(date, fileupload)
        path = fs.url(date)
        obj.upload_file=path
        obj.save()


    obj.policy_name = policyname
    obj.year_of_period = yearof_periods
    obj.description = description
    import datetime
    obj.date = datetime.datetime.now().date()
    obj.save()
    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/add_viewnewgovtpolicy/'</script>''')

def add_updatereqfn(request):
    return render(request,"admin/UPDATE REQ FN 29.html")

def add_updatereqfn_post(request):
    requirements=request.POST['textfield']
    return HttpResponse("ok")

def add_updatefertilizemngmnt(request,id):
    res=Fertilizers.objects.get(id=id)
    res2=Crop.objects.all()

    return render(request,"admin/UPDATEFERTLZMANAGE 17.html",{"data":res,"data2":res2})

def add_updatefertilizemngmnt_post(request):
    name=request.POST['textfield']
    type=request.POST['textfield2']
    price=request.POST['textfield3']
    availability=request.POST['textfield4']
    description=request.POST['textfield5']
    Crop=request.POST['Crop']
    id=request.POST['id']


    obj = Fertilizers.objects.get(id=id)
    obj.name = name
    obj.type = type
    obj.price = price
    obj.availability = availability
    obj.usage_details = description
    obj.CROP_id = Crop
    obj.save()
    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/add_viewfertlzmange/'</script>''')


def add_updatetechwing(request,id):
    res=Technical_wing.objects.get(id=id)
    return render(request,"admin/updateTECWING 7.html",{"data":res})

def add_updatetechwing_post(request):
    name=request.POST['textfield']
    place=request.POST['textfield2']
    post=request.POST['textfield3']
    pin=request.POST['textfield4']
    district=request.POST['textfield5']
    qualification=request.POST['textfield6']
    dob=request.POST['textfield7']
    gender=request.POST['textfield8']
    age=request.POST['textfield9']
    email=request.POST['textfield10']
    phone=request.POST['textfield11']
    id=request.POST['id']


    lobj = Login.objects.get(id=id)
    lobj.username = email
    lobj.password = phone
    lobj.save()

    obj = Technical_wing.objects.get(LOGIN_id=id)
    obj.name = name
    obj.place = place
    obj.post = post
    obj.pin = pin
    obj.district = district
    obj.qualification = qualification
    obj.date_of_birth = dob
    obj.gender = gender
    obj.age = age
    obj.email = email
    obj.phone = phone
    obj.save()
    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/add_viewtechwing/'</script>''')


def add_viewcompla(request):
    res=Complaints.objects.all()
    return render(request,"admin/VIEW COMPL 30.html",{"data":res})

def add_viewcompla_post(request):
    from_=request.POST['textfield']
    to=request.POST['textfield2']
    res=Complaints.objects.filter(date__range=[from_,to])
    return render(request,"admin/VIEW COMPL 30.html",{"data":res})



def add_viewconctbook(request):
    res=Contact_book.objects.all()
    return render(request,"admin/VIEW CONCT BK 34.html",{"data":res})


def add_viewconctbook_post(request):
    search=request.POST['textfield']
    res=Contact_book.objects.filter(contact_no__icontains=search)
    return render(request, "admin/VIEW CONCT BK 34.html", {"data": res})


def add_viewcrop(request):
    res=Crop.objects.all()
    return render(request,"admin/VIEW CROP 13.html",{"data":res})

def add_viewcrop_post(request):
    search=request.POST['textfield']
    res = Crop.objects.filter(item__icontains=search)
    return render(request, "admin/VIEW CROP 13.html", {"data": res})

def add_viewmachine(request):
    res=Machineries_Equipments.objects.all()
    return render(request,"admin/VIEW MECHINE 32.html",{"data":res})

def add_viewmachine_post(request):
    search=request.POST['textfield']
    res=Machineries_Equipments.objects.filter(item__icontains=search)
    return render(request, "admin/VIEW MECHINE 32.html", {"data": res})


def add_viewmarketprice(request):
    res=Market_price.objects.all()
    return render(request,"admin/VIEW MRKT PR 25.html",{"data":res})


def add_viewmarketprice_post(request):
    search=request.POST['textfield']
    res=Market_price.objects.filter(price__icontains=search)
    return render(request, "admin/VIEW MRKT PR 25.html", {"data": res})


def add_viewnewgovtpolicy(request):
    res=Policies.objects.all()
    return render(request,"admin/VIEW NEW GOV POLICY 22.html",{"data":res})

def add_viewnewgovtpolicy_post(request):
    search=request.POST['textfield']
    res=Policies.objects.filter(policy_name__icontains=search)
    return render(request,"admin/VIEW NEW GOV POLICY 22.html",{"data":res})


def add_viewreqfn(request):
    return render(request,"admin/VIEW REQ FN  28.html")

def add_viewdep(request):
    res=Department.objects.all()
    return render(request,"admin/viewdep 3.html",{"data":res})

def add_viewdep_post(request):
    search=request.POST['textfield']
    res=Department.objects.filter(department_name__icontains=search)
    return render(request,"admin/viewdep 3.html",{"data":res})


def add_viewfeedback(request):
    res=Feedback.objects.all()
    return render(request,"admin/VIEWFEEDBACK 11.html",{"data":res})

def add_viewfeedback_post(request):
    from_=request.POST['textfield']
    to=request.POST['textfield2']
    res=Feedback.objects.filter(date__range=[from_,to])
    return render(request,"admin/VIEWFEEDBACK 11.html",{"data":res})



def add_viewfertlzmange(request):
    res=Fertilizers.objects.all()
    return render(request,"admin/VIEWFERTLZMANGE 16.html",{"data":res})

def add_viewfertlzmange_post(request):
    search=request.POST['textfield']
    res=Fertilizers.objects.filter(name__icontains=search)
    return render(request,"admin/VIEWFERTLZMANGE 16.html",{"data":res})


def add_viewgennotfic(request):
    res=Notification.objects.all()
    return render(request,"admin/VIEWGENNOTFIC 10.html",{"data":res})

def add_viewgennotfic_post(request):
    from_=request.POST['textfield']
    to=request.POST['textfield2']
    res = Notification.objects.filter(date__range=[from_,to])
    return render(request, "admin/VIEWGENNOTFIC 10.html", {"data": res})


def add_viewpestimanage(request):
    res=Pesticides.objects.all()
    return render(request,"admin/VIEWPESTIMANAGE 19.html",{"data":res})

def add_viewpestimanage_post(request):
    search=request.POST['textfield']
    res=Pesticides.objects.filter(name__icontains=search)
    return render(request,"admin/VIEWPESTIMANAGE 19.html",{"data":res})


def add_viewtechwing(request):
    res=Technical_wing.objects.all()
    return render(request,"admin/VIEWTECWING 6.html",{"data":res})

def add_viewtechwing_post(request):
    search=request.POST['textfield']
    res = Technical_wing.objects.filter(name__icontains=search)
    return render(request, "admin/VIEWTECWING 6.html", {"data": res})


def add_adminhome(request):
    return render(request,"admin/home_index.html")

def add_adminhome_post(request):
    return HttpResponse("ok")

def add_editagricultural(request,id):
    res=Agricultural_officer.objects.get(id=id)
    res2=Department.objects.all()
    return render(request,"admin/EDITAGRICULTURAL 5.html",{"data":res,"data2":res2})

def add_editagricultural_post(request):
    name=request.POST['textfield']
    place=request.POST['textfield2']
    post=request.POST['textfield3']
    pin=request.POST['textfield4']
    district=request.POST['textfield5']
    department=request.POST['select']
    dob=request.POST['textfield7']
    gender=request.POST['textfield8']
    email=request.POST['textfield10']
    phone=request.POST['textfield11']
    age=request.POST['textfield6']
    id=request.POST['id']






    import random
    lobj=Login.objects.get(id=id)
    lobj.username=email
    lobj.save()

    obj=Agricultural_officer.objects.get(LOGIN_id=id)
    if 'fileField' in request.FILES:
        photo = request.FILES['fileField']
        from datetime import datetime
        date = datetime.now().strftime('%Y%m%d-%H%M%S')
        fs = FileSystemStorage()
        fs.save(date, photo)
        path = fs.url(date)
        obj.photo=path
        obj.save()


    obj.name=name
    obj.place=place
    obj.post=post
    obj.pin=pin
    obj.district=district
    obj.DEPARTMENT_id=department
    obj.date_of_birth=dob
    obj.gender=gender
    obj.email=email
    obj.age=age
    obj.phone=phone
    obj.save()
    return HttpResponse(
        '''<script>alert('Agriculture Updated Successfully');window.location='/myapp/add_viewagricultural_officer/'</script>''')


def add_agricultural(request):
    res=Department.objects.all()
    return render(request, "admin/ADDAGRICULTURAL 5.html",{'data':res})

def add_agricultural_post(request):
    name=request.POST['textfield']
    place=request.POST['textfield2']
    post=request.POST['textfield3']
    pin=request.POST['textfield4']
    district=request.POST['textfield5']
    age = request.POST['textfield6']
    department=request.POST['dept']
    dob=request.POST['textfield7']
    gender=request.POST['RadioGroup1']
    photo=request.FILES['fileField']
    email=request.POST['textfield10']
    phone=request.POST['textfield11']


    from datetime import datetime
    date=datetime.now().strftime('%Y%m%d-%H%M%S')
    fs=FileSystemStorage()
    fs.save(date,photo)
    path=fs.url(date)




    import random
    lobj=Login()
    lobj.username=email
    lobj.password=random.randint(0000,9999)
    lobj.type='agriculture_officer'
    lobj.save()

    obj=Agricultural_officer()
    obj.name=name
    obj.place=place
    obj.post=post
    obj.pin=pin
    obj.district=district
    obj.DEPARTMENT_id=department
    obj.date_of_birth=dob
    obj.gender=gender
    obj.photo=path
    obj.email=email
    obj.age=age
    obj.phone=phone
    obj.LOGIN=lobj
    obj.save()

    return HttpResponse('''<script>alert('Agriculture Add Successfully');window.location='/myapp/add_agricultural/'</script>''')



def adminchange_password(request):
    return render(request,'admin/adminchange password.html')

def adminchange_password_post(request):
    current=request.POST['textfield1']
    new=request.POST['textfield2']
    confirm=request.POST['textfield3']
    lobj=Login.objects.get(id=request.session['lid'])
    if lobj.password==current:
        if new==confirm:
            lobj.password=new
            lobj.save()
            return HttpResponse(
                '''<script>alert('password change Successfully');window.location='/myapp/login/'</script>''')
        else:
            return HttpResponse(
                '''<script>alert('invalid');window.location='/myapp/adminchange_password/'</script>''')
    else:
        return HttpResponse(
            '''<script>alert('invalid');window.location='/myapp/adminchange_password/'</script>''')




def complaint_reply(request,id):
    return render(request,'admin/complaint reply.html',{"id":id})

def complaint_reply_post(request):
    reply=request.POST['textfield2']
    id=request.POST['id']
    res=Complaints.objects.get(id=id)
    res.status='replied'
    res.reply=reply
    res.save()

    return HttpResponse(
        '''<script>alert('replied');window.location='/myapp/add_viewcompla/'</script>''')


def add_viewagricultural_officer(request):
    var=Agricultural_officer.objects.all()
    return render(request,"admin/VIEWAGRIOFFICER6.html",{'data':var})


def add_viewagricultural_officer_post(request):
    search=request.POST['textfield']
    var = Agricultural_officer.objects.filter(name__icontains=search)
    return render(request, "admin/VIEWAGRIOFFICER6.html", {'data': var})


def delete_department(request,id):
    Department.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewdep/'</script>''')
def delete_agricultural_officer(request,id):
    Agricultural_officer.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewagricultural_officer/'</script>''')
def delete_contactbook(request,id):
    Contact_book.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewconctbook/'</script>''')
def delete_marketprice(request,id):
    Market_price.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewmarketprice/'</script>''')
def delete_pesticides(request,id):
    Pesticides.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewpestimanage/'</script>''')
def delete_technicalwing(request,id):
    Technical_wing.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewtechwing/'</script>''')
def delete_machine(request,id):
    Machineries_Equipments.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewmachine/'</script>''')
def delete_newgvrnmntpolicy(request,id):
    Policies.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewnewgovtpolicy/'</script>''')
def delete_cropmngmnt(request,id):
    Crop.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewcrop/'</script>''')
def delete_fertilizersmngmnt(request,id):
    Fertilizers.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewfertlzmange/'</script>''')
def delete_genrlnotfctn(request,id):
    Notification.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted Successfully');window.location='/myapp/add_viewgennotfic/'</script>''')



def farmer_signup_post(request):
    uname=request.POST['username']
    password=request.POST['password']
    name=request.POST['name']
    place=request.POST['place']
    pin=request.POST['pin']
    post=request.POST['post']
    district=request.POST['district']
    phone=request.POST['phone']
    email=request.POST['email']
    age=request.POST['age']
    photo=request.POST['photo']
    import datetime
    import base64
    date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    a=base64.b64decode(photo)
    fh=open("C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\media\\"+date+".jpg","wb")
    path="/media/"+date+".jpg"
    fh.write(a)
    fh.close()
    lobj=Login()
    lobj.username=email
    lobj.password=password
    lobj.type='farmer'
    lobj.save()
    f=Farmer()
    f.name=name
    f.place=place
    f.pin=pin
    f.post=post
    f.district=district
    f.phone=phone
    f.email=email
    f.age=age
    f.photo=path
    f.LOGIN=lobj
    f.save()

    return JsonResponse({"status":"ok"})

def flutter_login(request):
    username = request.POST['name']
    password = request.POST['password']
    a = Login.objects.filter(username=username, password=password)
    if a.exists():
        b = Login.objects.get(username=username, password=password)
        if b.type == 'farmer':
            lid=b.id
            var=Farmer.objects.get(LOGIN_id=str(lid))
            name=var.name
            photo=var.photo
            return JsonResponse({"status": "ok", "lid":str(lid),'name':name,'photo':photo,'type':'farmer'})
        elif b.type=="technical wing":
            return JsonResponse({"status": "ok", "lid": b.id, 'type': 'technicalwing'})


        else:
            return JsonResponse({"status": "no"})


    else:

        return JsonResponse({"status":"no"})

def farmerviewprofile(request):
    lid=request.POST['lid']
    res=Farmer.objects.get(LOGIN_id=lid)
    return JsonResponse({"status":"ok","uname":res.name,"name":res.name,"place":res.place,
                         "pin":res.pin,"post":res.post,"district":res.district,"phone":res.phone,
                         "email":res.email,"age":res.age,"photo":res.photo})
def farmer_editprofile_post(request):
    uname=request.POST['username']
    password=request.POST['password']
    name=request.POST['name']
    place=request.POST['place']
    pin=request.POST['pin']
    post=request.POST['post']
    district=request.POST['district']
    phone=request.POST['phone']
    email=request.POST['email']
    age=request.POST['age']
    photo=request.POST['photo']
    lid=request.POST['lid']
    import datetime
    import base64
    date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    a=base64.b64decode(photo)
    fh=open("C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\media\\"+date+".jpg","wb")
    path="/media/"+date+".jpg"
    fh.write(a)
    fh.close()
    f=Farmer.objects.get(LOGIN_id=lid)
    if len(photo)>0:
        f.photo=path
        f.save()
    lobj=Login.objects.get(id=lid)
    lobj.username=uname
    lobj.password=password
    lobj.save()
    f.name=name
    f.place=place
    f.pin=pin
    f.post=post
    f.district=district
    f.phone=phone
    f.email=email
    f.age=age
    f.save()

    return JsonResponse({"status":"ok"})


def  farmer_view(request):
    res=Crop.objects.all()
    l=[]
    for i in res:
        l.append({"id":i.id,"item":i.item,"availability":i.availability,"price":i.price,"quantity":i.quantity,"photo":i.photo})
    return JsonResponse({"status":"ok","data":l})

def farmerviewfertilizers(request):
    cid=request.POST['cid']
    res=Fertilizers.objects.filter(CROP_id=cid)
    l=[]
    for i in res:
        l.append({"id": i.id, "name": i.name, "type": i.type, "availability": i.availability, "price": i.price, "usagedetails": i.usage_details})

    return JsonResponse({"status":"ok","data":l})

def farmerviewpesticides(request):
    cid=request.POST['cid']
    res=Pesticides.objects.filter(CROP_id=cid)
    l=[]
    for i in res:
        l.append({"id": i.id, "name": i.name, "type": i.type, "availability": i.availability, "price": i.price, "description": i.description})

    return JsonResponse({"status":"ok","data":l})


def farmerviewstockinagricultureoffice(request):
    res=Stock.objects.all()
    l=[]
    for i in res:
        l.append({"id": i.id, "quantity":i.quantity, "pesticides":i.PESTICIDES.name})
    return JsonResponse({"status": "ok", "data": l})





def farmerviewrequeststatus(request):
    res = Request.objects.all()
    l = []
    for i in res:
        l.append({"id": i.id, "name": i.name, "requested_item": i.requested_item, "date": i.date})
    return JsonResponse({"status": "ok", "data": l})

def farmerviewproductmanagement(request):
        res =Product.objects.all()
        l = []
        for i in res:
            l.append({"item": i.item, "name": i.name, "price": i.price, "availability": i.availability})
        return JsonResponse({"status": "ok", "data": l})


def farmerviewproductrequestfromotherfarmers(request):
    res = Product_request.objects.filter(status="pending")
    l = []
    for i in res:
        l.append({"id":i.id, "farmer_id": i.farmer_id, "requested_item": i.requested_item, "date": i.date, "status": i.status })
    print(l)
    return JsonResponse({"status": "ok", "data": l})

def farmerapproverequest(request):
    fid=request.POST["fid"]
    res = Product_request.objects.filter(id=fid).update(status="accepted")
    return JsonResponse({"status": "ok"})

def farmerrejectrequest(request):
    fid=request.POST["fid"]
    res = Product_request.objects.filter(id=fid).update(status="rejected")
    return JsonResponse({"status": "ok"})

def farmerviewacceptrequest(request):
    res = Product_request.objects.filter(status="accepted")
    l = []
    for i in res:
        l.append({"farmer_id": i.farmer_id, "requested_item": i.requested_item, "date": i.date, "status": i.status })
    return JsonResponse({"status": "ok", "data": l})

def farmerviewrejectrequest(request):
    res = Product_request.objects.filter(status="rejected")
    l = []
    for i in res:
        l.append({"farmer_id": i.farmer_id, "requested_item": i.requested_item, "date": i.date, "status": i.status })
    return JsonResponse({"status": "ok", "data": l})



def farmerviewproductfromotherfarmers(request):
    res = Product.objects.all()
    l = []
    for i in res:
        l.append({ "id": i.id, "name": i.name, "price": i.price, "availability": i.availability })
        print(l)
    return JsonResponse({"status": "ok", "data": l})


def farmerviewproductrequeststatus(request):
    res = Product_request.objects.all()
    l = []
    for i in res:
        l.append({"farmer_id": i.farmer_id, "requested_item": i.requested_item, "date": i.date, "status": i.status})
    return JsonResponse({"status": "ok", "data": l})

def farmerviewdoubtreply(request):
    lid=request.POST['lid']
    res = Doubts.objects.filter(FARMER__LOGIN_id=lid)
    l = []
    for i in res:
        l.append({"id": i.id,"FARMER": i.FARMER.name, "doubt": i.doubt, "date": i.date, "reply": i.reply, "stat": i.status })
    return JsonResponse({"status": "ok", "data": l})

def farmerviewlatesttrends(request):
    res = Latest_trends.objects.all()
    l = []
    for i in res:
        l.append({"date": i.date, "trends_details": i.trends_details })
    return JsonResponse({"status": "ok", "data": l})


def farmersendfeedback(request):
    lid=request.POST["lid"]
    feedback=request.POST["feedback"]
    a=Feedback()
    a.FARMER=Farmer.objects.get(LOGIN_id=lid)
    a.date=datetime.now().today().date()
    a.feedback=feedback
    a.save()
    return JsonResponse({"status": "ok"})

def farmersenddoubt(request):
    lid=request.POST["lid"]
    doubts=request.POST["Doubts"]
    aid=request.POST['aid']
    a=Doubts()
    a.FARMER=Farmer.objects.get(LOGIN_id=lid)
    a.AGRICULTURAL_ID_id=aid
    a.doubt=doubts
    a.date = datetime.now().today().date()
    a.reply="pending"
    a.status="pending"
    a.save()
    return JsonResponse({"status": "ok"})

def farmeraddproductmanagement(request):
    lid=request.POST["lid"]
    product=request.POST["Product"]
    price=request.POST["price"]
    availability=request.POST["availability"]

    a=Product()
    a.FARMER=Farmer.objects.get(LOGIN_id=lid)
    a.name= product
    a.price= price
    a.availability= availability
    a.save()
    return JsonResponse({"status": "ok"})


def farmerviewproductmanagement(request):
    lid=request.POST["lid"]
    res = Product.objects.filter(FARMER__LOGIN_id=lid)
    l = []
    for i in res:
        l.append({"id":i.id,"name": i.name, "price": i.price, "availability": i.availability})
    return JsonResponse({"status": "ok", "data": l})


def farmereditproductmanagement(request):
    pid=request.POST["pid"]
    lid=request.POST["lid"]
    print(pid)
    product=request.POST["Product"]
    price=request.POST["price"]
    availability=request.POST["availability"]

    a=Product.objects.get(id=pid)
    a.name= product
    a.price= price
    a.availability= availability
    a.save()
    return JsonResponse({"status": "ok"})



def farmerdeleteproductmanagement(request):
    pid=request.POST["pid"]
    res=Product.objects.filter(id=pid).delete()
    return JsonResponse({"status": "ok"})


def farmerviewnotifications(request):
    res=Notification.objects.all()
    l=[]
    for i in res:
        l.append({'id':i.id,'date':i.date,'time':i.time,'notification':i.notification,'title':i.title})
    return JsonResponse({"status": "ok","data": l})



def farmerviewagricultureofficer(request):
    res = Agricultural_officer.objects.all()
    l = []
    for i in res:
        l.append({"id":i.id,"dname":i.DEPARTMENT.department_name,"name":i.name,"place":i.place,"post":i.post,"pin":i.pin,"district":i.district,"gender":i.gender,"date_of_birth":i.date_of_birth,"phone":i.phone,"photo":i.photo,"email":i.email,"age":i.age,"alid":i.LOGIN.id })

    print(l)
    return JsonResponse({"status": "ok","data": l})


def farmeraddquantity(request):
    lid=request.POST["lid"]
    opid=request.POST["opid"]
    print(lid,"lid")
    print(opid,"opid")


    quantity=request.POST["quantity"]


    a=Cart()
    a.FARMER=Farmer.objects.get(LOGIN_id=lid)
    a.quantity=quantity
    a.PRODUCT_id=opid
    a.save()
    return JsonResponse({"status": "ok"})


def farmerviewquantity(request):
    lid = request.POST["lid"]
    res =Cart.objects.filter(FARMER__LOGIN_id=lid)
    l = []

    print(res)
    for i in res:
        tamount=int(i.quantity)*int(i.PRODUCT.price)
        l.append({"id":i.id,"quantity": i.quantity,"tamount": str(tamount), "Product": i.PRODUCT.name})

    return JsonResponse({"status": "ok", "data": l})


def farmervieworder(request):
    lid=request.POST["lid"]
    res = Order_Main.objects.filter(FARMER__LOGIN_id=lid)
    l = []
    for i in res:
        l.append({"id":i.id,"date": i.date, "amount": i.amount})
    return JsonResponse({"status": "ok", "data": l})


def farmerviewordersub(request):
    oid=request.POST["oid"]
    res = Order_Sub.objects.filter(ORDER_MAIN_id=oid)
    l = []
    for i in res:
        l.append({"id":i.id,"quantity": i.quantity, "name": i.PRODUCT.name, "price": i.PRODUCT.price})
    print(l)
    return JsonResponse({"status": "ok", "data": l})

def farmerviewordermain(request):
    oid=request.POST["oid"]
    res = Order_Main.objects.filter(ORDER__id=oid)
    l = []
    for i in res:
        l.append({"id":i.id,"date": i.date, "amount": i.amount})
    return JsonResponse({"status": "ok", "data": l})

def farmerviewnewgovpolicies(request):
    res=Policies.objects.all()
    l=[]
    for i in res:
        l.append({"id": i.id, "policy_name": i.policy_name, "date": i.date,  "year_of_period": i.year_of_period, "description": i.description, "upload_file": i.upload_file})
    return JsonResponse({"status": "ok", "data": l})

#============Agriculture===========


def agr_add_viewcrop(request):
    res=Crop.objects.all()
    return render(request,"officer/viewcrop.html",{"data":res})

def agr_add_viewcrop_post(request):
    search=request.POST['textfield']
    res = Crop.objects.filter(item__icontains=search)
    return render(request, "officer/viewcrop.html", {"data": res})

def add_viewfertlizers(request):
    res=Fertilizers.objects.all()
    return render(request,"officer/viewfertilizers.html",{"data":res})

def add_viewfertlizers_post(request):
    search=request.POST['textfield']
    res=Fertilizers.objects.filter(name__icontains=search)
    return render(request,"officer/viewfertilizers.html",{"data":res})

def add_viewpesticides(request):
    res=Pesticides.objects.all()
    return render(request,"officer/viewpesticides.html",{"data":res})

def add_viewpesticides_post(request):
    search=request.POST['textfield']
    res=Pesticides.objects.filter(name__icontains=search)
    return render(request,"officer/viewpesticides.html",{"data":res})

def add_viewnotifications(request):
    res=Notification.objects.all()
    return render(request,"officer/viewnotifications.html",{"data":res})

def add_viewnotifications_post(request):
    search=request.POST['textfield']
    res=Notification.objects.filter(name__icontains=search)
    return render(request,"officer/viewnotifications.html",{"data":res})


def add_home(request):
    return render(request,"officer/officer_index.html",)


def add_home_post(request):
    return render(request, "officer/home.html", )


def agri_viewprofile(request):

    a=Agricultural_officer.objects.get(LOGIN_id= request.session["lid"])

    return render(request,"officer/viewprofile.html",{'data':a})



def agrichange_password(request):
    return render(request,'officer/agrichangepassword.html')

def agrichange_password_post(request):
    current=request.POST['textfield1']
    new=request.POST['textfield2']
    confirm=request.POST['textfield3']
    lobj=Login.objects.get(id=request.session['lid'])
    if lobj.password==current:
        if new==confirm:
            lobj.password=new
            lobj.save()
            return HttpResponse(
                '''<script>alert('password change Successfully');window.location='/myapp/login/'</script>''')
        else:
            return HttpResponse(
                '''<script>alert('invalid');window.location='/myapp/agrichange_password/'</script>''')
    else:
        return HttpResponse(
            '''<script>alert('invalid');window.location='/myapp/agrichange_password/'</script>''')



def agriviewdoubt(request):
    res=Doubts.objects.filter(AGRICULTURAL_ID__LOGIN_id=request.session['lid'])
    return render(request,'officer/doubtclearancewithfarmers.html',{"data":res})

def agri_viewdoubt_post(request):
    FROM=request.POST['textfield']
    TO=request.POST['textfield2']
    res=Doubts.objects.filter(AGRICULTURAL_ID__LOGIN_id=request.session['lid'],date__range=[FROM,TO])
    return render(request,'officer/doubtclearancewithfarmers.html',{"data":res})

def agridoubtreply(request,id):

    return render(request,'officer/doubtreply.html',{"id":id})

def agri_doubtreply_post(request):
    reply = request.POST['textfield2']
    id = request.POST['id']
    res = Doubts.objects.get(id=id)
    res.status = 'replied'
    res.reply = reply
    res.save()

    return HttpResponse(
        '''<script>alert('replied');window.location='/myapp/agri_viewdoubt/'</script>''')
def viewrequest(request):
    res=Request.objects.filter(status='pending')
    return render(request,'officer/viewrequest.html',{"data":res})

def viewrequest_post(request):
    f=request.POST['textfield']
    t=request.POST['textfield2']
    res=Request.objects.filter(date__range=[f,t],status='pending')
    return render(request,'officer/viewrequest.html',{"data":res})



def viewapprovedrequest(request):
    res=Request.objects.filter(status='approved')
    return render(request,'officer/viewrequestapproved.html',{"data":res})

def viewapprovedrequest_post(request):
    f=request.POST['textfield']
    t=request.POST['textfield2']
    res=Request.objects.filter(date__range=[f,t],status='approved')
    return render(request,'officer/viewrequestapproved.html',{"data":res})



def approve_request(request,rid):
    res=Request.objects.filter(id=rid).update(status="approved")
    return HttpResponse(
        '''<script>alert('Approved Success');window.location='/myapp/add_home/'</script>''')



def reject_request(request,rid):
    res=Request.objects.filter(id=rid).update(status="rejected")
    return HttpResponse(
        '''<script>alert('Approved Success');window.location='/myapp/add_home/'</script>''')

def updatestock(request,id):
    return render(request,'officer/updatestock.html',{"id":id})

def updatestock_post(request):
    st= request.POST['textfield2']
    id = request.POST['id']
    print(id)
    res = Stock.objects.get(PESTICIDES__id=id)
    res.availability=st
    res.save()

    return HttpResponse(
        '''<script>alert('updated successfully');window.location='/myapp/agr_add_viewcrop/'</script>''')


def updatestockpesticides(request,id):

    return render(request,'officer/updatestock.html',{"id":id})

from django.http import HttpResponse
from .models import Stock, Pesticides

def updatestockpesticides_post(request):
    stock = request.POST.get('textfield2')
    pesticide_id = request.POST.get('id')

    try:
        # Attempt to find an existing Stock entry based on the Pesticide ID
        existing_stock = Stock.objects.filter(PESTICIDES__id=pesticide_id).first()

        if existing_stock:
            # If stock exists, update it
            existing_stock.quantity = stock
            existing_stock.save()
            rr = Pesticides.objects.filter(id=pesticide_id).update(availability=stock)
        else:
            # If stock doesn't exist, create a new entry
            new_stock = Stock()
            new_stock.quantity = stock
            new_stock.PESTICIDES = Pesticides.objects.get(id=pesticide_id)
            new_stock.save()
            rr = Pesticides.objects.filter(id=pesticide_id).update(availability=stock)


        return HttpResponse(
            '''<script>alert('Updated successfully');window.location='/myapp/add_home/'</script>'''
        )

    except Pesticides.DoesNotExist:
        return HttpResponse(
            '''<script>alert('Pesticide not found');window.location='/myapp/add_home/'</script>'''
        )

def updatestockfertilizers(request,id):

    return render(request,'officer/updatestockfertilizers.html',{"id":id})

def updatestockfertilizers_post(request):
    stock= request.POST['textfield2']
    id = request.POST['id']
    res = Fertilizers.objects.get(id=id)
    res.availability=stock
    res.save()

    return HttpResponse(
        '''<script>alert('updated successfully');window.location='/myapp/agr_add_viewcrop/'</script>''')



# def sendrequestforcpf(request,id):
#     return render(request, 'farmer/updatestockfertilizers.html', {"id": id})


# def sendrequestforcpf_post(request):
#     lid=request.POST["lid"]
#     aid =request.POST["aid"]
#     a=Request()
#     a.FARMER=Farmer.objects.get(LOGIN_id=lid)
#     a.
#     a.save()
#     return JsonResponse({"status": "ok"})
#
#


def PredictDisease(request):
    photo=request.POST['photo']
    import datetime
    import base64
    date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    a=base64.b64decode(photo)
    fh=open("C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\media\\a.jpg","wb")
    fh.write(a)
    fh.close()
    import tensorflow as tf
    import sys
    import os

    # Disable tensorflow compilation warnings
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
    import tensorflow as tf

    # image_path = sys.argv[1]
    # image_path="C:\\Users\\ELCOT-Lenovo\\Documents\\images\\sign_dataset\\test\\A\\color_0_0016"
    # Read the image_data

    image_data = tf.gfile.FastGFile(
        "C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\media\\a.jpg",
        'rb').read()
    # Loads label file, strips off carriage return
    label_lines = [line.rstrip() for line
                   in tf.gfile.GFile("C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\myapp\\logsold\\output_labels.txt")]

    sc=""
    # Unpersists graph from file
    with tf.gfile.FastGFile("C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\myapp\\logsold\\output_graph.pb", 'rb') as f:
        graph_def = tf.GraphDef()
        graph_def.ParseFromString(f.read())
        _ = tf.import_graph_def(graph_def, name='')
    df = []
    with tf.Session() as sess:
        # Feed the image_data as input to the graph and get first prediction
        softmax_tensor = sess.graph.get_tensor_by_name('final_result:0')

        predictions = sess.run(softmax_tensor, \
                               {'DecodeJpeg/contents:0': image_data})

        # Sort to show labels of first prediction in order of confidence
        top_k = predictions[0].argsort()[-len(predictions[0]):][::-1]

        for node_id in top_k:
            human_string = label_lines[node_id]
            score = predictions[0][node_id]
            print('%s (score = %.5f)' % (human_string, score))
            df.append(human_string)
            sc=float(score)
            break
    result =  df[0]
    return JsonResponse({"status":"ok","result":'Result:\n'+result,'score':sc})

def techwingchange_password_post(request):
    current=request.POST['current']
    newpass=request.POST['newpass']
    confirm=request.POST['confirm']
    lid=request.POST['lid']
    lobj=Login.objects.get(id=lid)
    if lobj.password==current:
        if newpass==confirm:
            lobj.password=newpass
            lobj.save()
            return JsonResponse({"status": "ok"})

        else:
            return JsonResponse({"status": "not ok"})
    else:
        return JsonResponse({"status": "not ok"})

def farmerchange_password_post(request):
    current=request.POST['current']
    newpass=request.POST['newpass']
    confirm=request.POST['confirm']
    lid=request.POST['lid']
    lobj=Login.objects.get(id=lid)
    if lobj.password==current:
        if newpass==confirm:
            lobj.password=newpass
            lobj.save()
            return JsonResponse({"status": "ok"})

        else:
            return JsonResponse({"status": "not ok"})
    else:
        return JsonResponse({"status": "not ok"})


def farmer_makepayment(request):
    lid=request.POST['lid']
    res = Cart.objects.filter(FARMER__LOGIN_id=lid).values_list('FARMER_id').distinct()

    for i in res:
        print(i)
        mytotal = 0

        res2 = Cart.objects.filter(FARMER__LOGIN_id=lid,FARMER_id=i[0])

        boj = Order_Main()
        boj.FARMER = Farmer.objects.get(LOGIN_id=lid)
        # t=i.amount*i.qty
        boj.amount = 0
        import datetime
        boj.date = datetime.datetime.now().date().today()
        boj.FARMER_id = i[0]
        # boj = Stock.objects.get(PRODUCT_id=[0])
        boj.save()



        for j in res2:
            bs=Order_Sub()
            bs.ORDER_MAIN_id=boj.id
            bs.PRODUCT_id=j.PRODUCT.id
            bs.quantity=j.quantity
            bs.save()

            mytotal+=(float(j.PRODUCT.price)*int(j.quantity))

        print(mytotal)

        Cart.objects.filter(FARMER_id=i[0], FARMER__LOGIN_id=lid).delete()
        boj=Order_Main.objects.get(id=boj.id)
        boj.amount=mytotal
        boj.save()


            #
            # for i in
    return JsonResponse({'k':'0','status':"ok"})




def cropprediction_post(request):
    N=float(request.POST['N'])
    P=float(request.POST['P'])
    K=float(request.POST['K'])
    Temperature=float(request.POST['Temperature'])
    Humidity=float(request.POST['Humidity'])
    Rainfall=float(request.POST['Rainfall'])
    Ph=float(request.POST['Ph'])


    p="C:\\Users\\Acer\\PycharmProjects\\farmersapp\\myapp\\Crop_recommendation.csv"


    test=[N,P,K,Temperature,Humidity,Ph,Rainfall]

    import  pandas as pd

    data= pd.read_csv(p)

    feature= data.values[:,:7]
    labels= data.values[:,7]


    from sklearn.ensemble   import RandomForestClassifier

    r=RandomForestClassifier()

    r.fit(feature,labels)


    res=r.predict([test])


    print(res)

    return JsonResponse({"status": "ok","result": res[0]})


def farmersendrequest(request):
    lid=request.POST["lid"]
    pid=request.POST['pid']
    a=Request()
    a.FARMER=Farmer.objects.get(LOGIN_id=lid)
    a.PESTICIDES_id=pid
    a.date = datetime.now().today().date()
    a.status="pending"
    a.save()
    return JsonResponse({"status": "ok"})


def chat_send(request):
    FROM_id=request.POST['from_id']
    TOID_id=request.POST['to_id']
    msg=request.POST['message']

    from  datetime import datetime
    c=Chat()
    c.FROMID_id=FROM_id
    c.TOID_id=TOID_id
    c.chat=msg
    c.date=datetime.now().date()
    c.save()
    return JsonResponse({'status':"ok"})

def chat_view_and(request):
    from_id=request.POST['from_id']
    to_id=request.POST['to_id']
    l=[]
    data1=Chat.objects.filter(FROMID_id=from_id,TOID_id=to_id).order_by('id')
    data2=Chat.objects.filter(FROMID_id=to_id,TOID_id=from_id).order_by('id')

    data= data1 | data2
    print(data)

    for res in data:
        l.append({'id':res.id,'from':res.FROMID.id,'to':res.TOID.id,'msg':res.chat,'date':res.date})

    return JsonResponse({'status':"ok",'data':l})



def tech_view_profile(request):
    lid=request.POST['lid']
    res=Technical_wing.objects.get(LOGIN__id=lid)
    return JsonResponse({"status":"ok","id":res.id,"name":res.name,"place":res.place,"post":res.post,"pin":res.pin,
                         "district":res.district,"qualification":res.qualification,"dob":res.date_of_birth,"gender":res.gender,
                         "age":res.age,"email":res.email,"phone":res.phone})






def recognize_face(request):

    lid=request.POST["lid"]
    print(lid)
    photo=request.FILES['file']
    print(photo)
    fs=FileSystemStorage()
    var='a.jpg'
    fs.save(var,photo)
    # photo = request.POST['photo']
    # import datetime
    # import base64
    # date = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    # a = base64.b64decode(photo)
    # fh = open("C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\media\\a.jpg", "wb")
    # fh.write(a)
    # fh.close()
    import tensorflow as tf
    import sys
    import os

    # Disable tensorflow compilation warnings
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
    import tensorflow as tf

    # image_path = sys.argv[1]
    # image_path="C:\\Users\\ELCOT-Lenovo\\Documents\\images\\sign_dataset\\test\\A\\color_0_0016"
    # Read the image_data
    image_data = tf.gfile.FastGFile(
        "C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\media\\a.jpg",
        'rb').read()
    # Loads label file, strips off carriage return
    label_lines = [line.rstrip() for line
                   in tf.gfile.GFile(
            "C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\myapp\\logsold\\output_labels.txt")]

    # Unpersists graph from file
    with tf.gfile.FastGFile(
            "C:\\Users\\logicaa\\Desktop\\riss clt\\farmersapp\\farmersapp\\myapp\\logsold\\output_graph.pb",
            'rb') as f:
        graph_def = tf.GraphDef()
        graph_def.ParseFromString(f.read())
        _ = tf.import_graph_def(graph_def, name='')
    df = []
    with tf.Session() as sess:
        # Feed the image_data as input to the graph and get first prediction
        softmax_tensor = sess.graph.get_tensor_by_name('final_result:0')

        predictions = sess.run(softmax_tensor, \
                               {'DecodeJpeg/contents:0': image_data})

        # Sort to show labels of first prediction in order of confidence
        top_k = predictions[0].argsort()[-len(predictions[0]):][::-1]

        for node_id in top_k:
            human_string = label_lines[node_id]
            score = predictions[0][node_id]
            print('%s (score = %.5f)' % (human_string, score))
            df.append(human_string)
            sc = float(score)
            result = df[0]

    return  JsonResponse(
            {

                'status':'ok',
                'result':result,
                "score":sc
            }
        )





def user_send_complaint(request):
    comp=request.POST['complaint']
    lid=request.POST['lid']
    res=Complaints()
    res.complaints=comp
    res.date=datetime.now().date()
    res.reply="pending"
    res.status="pending"
    res.FARMER=Farmer.objects.get(LOGIN__id=lid)
    res.save()
    return JsonResponse({"status":"ok"})



def view_complaint_reply(request):
    lid=request.POST['lid']
    res=Complaints.objects.filter(FARMER__LOGIN__id=lid)
    l=[]
    for i in res:
        l.append({"id":i.id,"complaint":i.complaints,"date":i.date,"reply":i.reply,"status":i.status})
    return JsonResponse({"status":"ok","data":l})






##################################### chat ####################




def officerchat(request, id):
    request.session["userid"] = id
    cid = str(request.session["userid"])
    request.session["new"] = cid
    qry = Farmer.objects.get(LOGIN_id=cid)

    return render(request, "officer/Chat.html", {'photo': qry.photo, 'name': qry.name, 'toid': cid})


def officerchat_view(request):
    fromid = request.session["lid"]
    toid = request.session["userid"]
    qry = Farmer.objects.get(LOGIN_id=request.session["userid"])
    from django.db.models import Q

    res = Chat.objects.filter(Q(FROMID_id=fromid, TOID_id=toid) | Q(FROMID_id=toid, TOID_id=fromid))
    l = []

    for i in res:
        l.append({"id": i.id, "message": i.chat, "to": i.TOID_id, "date": i.date, "from": i.FROMID_id})

    return JsonResponse({'photo': qry.photo, "data": l, 'name': qry.name, 'toid': request.session["userid"]})


def officerchat_send(request, msg):
    lid = request.session["lid"]
    toid = request.session["userid"]
    message = msg

    import datetime
    d = datetime.datetime.now().date()
    chatobt = Chat()
    chatobt.chat = message
    chatobt.TOID_id = toid
    chatobt.FROMID_id = lid
    chatobt.date = d
    chatobt.save()

    return JsonResponse({"status": "ok"})





def farmer_view_tech(request):
    res=Technical_wing.objects.all()
    l=[]
    for i in res:
        l.append({"id":i.id,"dname":i.name,"place":i.place,"post":i.post,"pin":i.pin,
                  "district":i.district,"qualification":i.qualification,"dob":i.date_of_birth,
                  "gender":i.gender,"age":i.age,"email":i.email,"phone":i.phone,"tlid":i.LOGIN.id})
    return JsonResponse({'status':"ok","data":l})




def user_send_doubt(request):
    FROM_id=request.POST['from_id']
    TOID_id=request.POST['to_id']
    msg=request.POST['message']

    from  datetime import datetime
    c=Doubt()
    c.FROM_id=FROM_id
    c.TO_id=TOID_id
    c.doubt=msg
    c.date=datetime.now().date()
    c.save()
    return JsonResponse({'status':"ok"})

def user_view_doubt(request):
    from_id=request.POST['from_id']
    to_id=request.POST['to_id']
    l=[]
    data1=Doubt.objects.filter(FROM_id=from_id,TO_id=to_id).order_by('id')
    data2=Doubt.objects.filter(FROM_id=to_id,TO_id=from_id).order_by('id')

    data= data1 | data2
    print(data)

    for res in data:
        l.append({'id':res.id,'from':res.FROM.id,'to':res.TO.id,'msg':res.doubt,'date':res.date})

    return JsonResponse({'status':"ok",'data':l})



def tech_view_farmer(request):
    res=Farmer.objects.all()
    l=[]
    for i in res:
        l.append({"id":i.id,"name":i.name,"photo":i.photo,"flid":i.LOGIN.id})
    return JsonResponse({"status":"ok","data":l})