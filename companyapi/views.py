from django.http import HttpResponse
def home_page(request):
    print("Home page is requested")
    return HttpResponse("This is home page")