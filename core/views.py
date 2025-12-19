from django.shortcuts import render,redirect
from .models import Project,Client,Contact,Newsletter
def home(request):
    projects=Project.objects.all()
    clients=Client.objects.all()
    if request.method=='POST':
        if 'contact_submit' in request.POST:
            Contact.objects.create(
                full_name=request.POST['full_name'],
                email=request.POST['email'],
                mobile=request.POST['mobile'],
                city=request.POST['city']
            )
        if 'newsletter_submit' in request.POST:
            Newsletter.objects.create(email=request.POST['newsletter_email'])
        return redirect('/')
    return render(request,'index.html',{'projects':projects,'clients':clients})
