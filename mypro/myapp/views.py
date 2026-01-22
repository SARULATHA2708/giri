from django.http import HttpResponse
def home(request):
    return HttpResponse("T4TEQ Software Solutions")
def about(request):
    return HttpResponse("It is a training institute")
def course(request):
    return HttpResponse("IT related courses")