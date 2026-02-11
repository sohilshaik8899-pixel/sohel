from django.http import HttpResponse

def home(request):
    return HttpResponse("HELLO WELLCOME TO KKR & KSR")