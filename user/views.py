from django.shortcuts import render
from .models import *
from django.http import HttpResponse
import datetime
from django.db import connection
from django.db.models import Q

# Create your views here.
def index(request):
    return render(request,'user/index.html')
def login(request):
    if request.method=="POST":
        email=request.POST.get("userid")
        password=request.POST.get("password")
        currentuser=myregister.objects.filter(uname=email,passwd=password)
        if currentuser:
            request.session['user']=email
            request.session['pic']=str(currentuser[0].pic)
            request.session['name']=str(currentuser[0].name)
            return HttpResponse("<script>alert('Login is  Succesful');window.location.href='/user/login';</script>")
        else:
            return HttpResponse("<script>alert('UserId and Password mismatch');window.location.href='/user/login';</script>")
    return render(request,'user/login.html')
######################################################################################3
def signup(request):
    s=False
    if request.method=="POST":
        Name=request.POST.get('name')
        Mname=request.POST.get('mname')
        Lname=request.POST.get('lname')
        fullname=Name+' '+Mname+' '+Lname
        Email=request.POST.get('email')
        Password=request.POST.get('passwd')
        Cpassword=request.POST.get('cpasswd')
        Address=request.POST.get('msg')
        Picture=request.FILES.get('ppic')
        if(Email.endswith('@suraj.in')):
            myregister(name=fullname,uname=Email,passwd=Password,address=Address,pic=Picture).save()
            s=True
        else:
            return HttpResponse("<script>alert('Emails must should with @suraj.in');window.location.href='/user/signup';</script>")
    mydict={"status":s}
    return render(request,'user/signup.html',context=mydict)

####################################################################################################################################
def contact(request):
    s=False
    if request.method=="POST":
        a=request.POST.get('name')
        b=request.POST.get('email')
        c=request.POST.get('mob')
        d=request.POST.get('msg')
        contactInfo(Name=a,Email=b,Mobile=c,Msg=d).save()
        s=True
    return render(request,'user/contact.html',context={"msg":s})

##################################################################################################################################
def policy(request):
    return render(request,'user/policy.html')

###############################################################################################################################
def gallery(request):
    x=ugallery.objects.all().order_by('-id')
    mydict={"data":x}
    return render(request,'user/gallery.html',context=mydict)

#############################################################################
def mymail(request):
    if request.session.get('user'):
        senderid=request.session.get('user')
        if request.GET.get('mid'):
            mid=request.GET.get('mid')
            cursor=connection.cursor()
            mail=message.objects.filter(id=mid)
            if mail[0].isstar == 'False':
                cursor.execute("update user_message set isstar='True' where id="+mid+"")
            else:
                cursor.execute("update user_message set isstar='False' where id=" + mid + "")
        inbox=message.objects.filter(msgto=senderid,isdeleted='False',deletebyrec=False).order_by('-id')
        if request.method == 'GET':
            searchkey=request.GET.get('searchkey')
            if searchkey is not None :
                inbox=message.objects.filter(Q(msgto=senderid) & (Q(msgtitle__icontains=searchkey) | Q(msgfrom__icontains=searchkey) | Q(msgdesc__icontains=searchkey)))
        i=0
        for row in inbox:
            if len(row.msgdesc)>100:
                inbox[i].msgdesc=inbox[i].msgdesc[0:100]+'......'
            i=i+1
        if request.method=='POST':
            receiverid=request.POST.get('recmail')
            mailtitle=request.POST.get('title')
            mailmsg=request.POST.get('message')
            mailattach=request.FILES.get('mailfile')
            message(msgfrom=senderid, msgto=receiverid, msgtitle=mailtitle, msgdesc=mailmsg, msgtime=datetime.datetime.now(), status='True', isstar='False', isdeleted='False', msgfile=mailattach).save()
            return HttpResponse("<script>alert('Mail sent Successfully...');window.location.href='/user/mymail';</script>")
        return render(request, 'user/mymail.html',{'inbox':inbox})
    else:
        return HttpResponse("<script>alert('Login first to access');window.location.href='/user/login';</script>")
###########################################################################
def logout(request):
    del request.session['user']
    del request.session['name']
    del request.session['pic']
    return render(request,'user/index.html')

####################################################
def messagedetail(request):
    if request.GET.get('mid'):
        if request.GET.get('type'):
            mid=request.GET.get('mid')
            type=request.GET.get('type')
            cursor=connection.cursor()
            if type == 'sender':
                cursor.execute("select u.name,u.uname,u.pic,m.msgtitle,m.msgdesc,m.msgtime from user_myregister u,user_message m where m.id="+mid+" and m.msgfrom=u.uname")
            elif type == 'rec':
                cursor.execute("select u.name,u.uname,u.pic,m.msgtitle,m.msgdesc,m.msgtime from user_myregister u,user_message m where m.id="+mid+" and m.msgto=u.uname")
            msgdetail=cursor.fetchall()
            return render(request, 'user/message.html',{'msgdetail':msgdetail})
    else:
        return HttpResponse("<script>alert('Some Parmeters Are Missing. Try Again');window.location.href='/user/mymail';</script>")
##########################################################
def sent(request):
    if request.session.get('user'):
        senderid=request.session.get('user')
        inbox=message.objects.filter(msgfrom=senderid,isdeleted='False',deletebysender=False).order_by('-id')
        i = 0
        for row in inbox:
            if len(row.msgdesc)>100:
                inbox[i].msgdesc = inbox[i].msgdesc[0:100] + '......'
            i = i + 1
        if request.method=='POST':
            receiverid=request.POST.get('recmail')
            mailtitle=request.POST.get('title')
            mailmsg=request.POST.get('message')
            mailattach=request.FILES.get('mailfile')
            message(msgfrom=senderid, msgto=receiverid, msgtitle=mailtitle, msgdesc=mailmsg, msgtime=datetime.datetime.now(), status='True', isstar='False', isdeleted='False', msgfile=mailattach).save()
            return HttpResponse("<script>alert('Mail sent Successfully...');window.location.href='/user/sent';</script>")
        return render(request, 'user/sent.html',{'inbox':inbox})
    else:
        return HttpResponse("<script>alert('Login first to access');window.location.href='/user/login';</script>")
#######################################################################################################################
def starred(request):
    if request.session.get('user'):
        senderid=request.session.get('user')
        if request.GET.get('mid'):
            mid=request.GET.get('mid')
            cursor=connection.cursor()
            mail=message.objects.filter(id=mid)
            if mail[0].isstar == 'False':
                cursor.execute("update user_message set isstar='True' where id="+mid+"")
            else:
                cursor.execute("update user_message set isstar='False' where id=" + mid + "")
        inbox=message.objects.filter(msgto=senderid,isdeleted='False',isstar='True').order_by('-id')
        i=0
        for row in inbox:
            if len(row.msgdesc)>100:
                inbox[i].msgdesc=inbox[i].msgdesc[0:100]+'......'
            i=i+1
        if request.method=='POST':
            receiverid=request.POST.get('recmail')
            mailtitle=request.POST.get('title')
            mailmsg=request.POST.get('message')
            mailattach=request.FILES.get('mailfile')
            message(msgfrom=senderid, msgto=receiverid, msgtitle=mailtitle, msgdesc=mailmsg, msgtime=datetime.datetime.now(), status='True', isstar='False', isdeleted='False', msgfile=mailattach).save()
            return HttpResponse("<script>alert('Mail sent Successfully...');window.location.href='/user/starred';</script>")
        return render(request, 'user/starred.html',{'inbox':inbox})
    else:
        return HttpResponse("<script>alert('Login first to access');window.location.href='/user/login';</script>")
##########################################################################################################################################################
def deletemail(request):
    if request.GET.get('mid'):
        if request.GET.get('type'):
            mid=request.GET.get('mid')
            type=request.GET.get('type')
            cursor=connection.cursor()
            if type == 'sender':
                cursor.execute("update user_message set deletebyrec=True where id="+mid+"")
            elif type == 'rec':
                cursor.execute("update user_message set deletebysender=True where id="+mid+"")
            return HttpResponse("<script>alert('Mail Deleted');window.location.href='/user/mymail';</script>")
    else:
        return HttpResponse("<script>alert('Some Parmeters Are Missing. Try Again');window.location.href='/user/mymail';</script>")

def bin(request):
    if request.session.get('user'):
        senderid=request.session.get('user')
        inbox=message.objects.filter(msgto=senderid,isdeleted='False',deletebyrec=True).order_by('-id')
        i=0
        for row in inbox:
            if len(row.msgdesc)>100:
                inbox[i].msgdesc=inbox[i].msgdesc[0:100]+'......'
            i=i+1
        if request.method=='POST':
            receiverid=request.POST.get('recmail')
            mailtitle=request.POST.get('title')
            mailmsg=request.POST.get('message')
            mailattach=request.FILES.get('mailfile')
            message(msgfrom=senderid, msgto=receiverid, msgtitle=mailtitle, msgdesc=mailmsg, msgtime=datetime.datetime.now(), status='True', isstar='False', isdeleted='False', msgfile=mailattach).save()
            return HttpResponse("<script>alert('Deleted Successfully...');window.location.href='/user/bin';</script>")
        return render(request,'user/bin.html',{'inbox':inbox})
    else:
        return HttpResponse("<script>alert('Login first to access');window.location.href='/user/bin';</script>")