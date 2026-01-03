from django.shortcuts import render

# Create your views here.
def handler404(request, exception):
    return render(request, 'error_handling_app/404.html', status=404)

def handler500(request):
    return render(request, 'error_handling_app/500.html', status=500)

def csrf_failure(request, reason=""):
    return render(request, 'error_handling_app/csrf_failure.html', status=403)