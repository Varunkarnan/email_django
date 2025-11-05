from django.shortcuts import render
from django.core.mail import send_mail
from django.http import request,response,HttpResponse
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.conf import settings

# Create your views here.

def form(request):
    return render(request, 'email_app/email.html')

def email(request):
    if request.method=='POST':
        email=request.POST.get('email')
        subject = "Hi User! you clicked the email"
        message = render_to_string(
            'email_app/notification.html',
        )

        email_message= EmailMessage(
            subject = subject,
            body=message,
            from_email=settings.EMAIL_HOST_USER,
            to=[email]
        )
        email_message.content_subtype = 'html'  
        email_message.send()

        return HttpResponse("Email sent successfully!")
    return HttpResponse("Invalid request method")