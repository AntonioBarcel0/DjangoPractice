from django.http import HttpResponse
from django.shortcuts import render

from hospitalapp.forms import citaPaciente


# Create your views here.
def index(request):
    return HttpResponse("Hello world")


def process_form(request) : 
    name = request.POST.get("name")
    surname = request.POST.get("surname")
    dni = request.POST.get("dni")
    date = request.POST.get("date")
    hour = request.POST.get("hour")
    treatment = request.POST.get("treatment")
    nameTreatment = request.POST.get("nametreatment")
    quantity = request.POST.get("quantity")
    return HttpResponse(f"Recibido: {name}, {surname}, {dni}, {date}, {hour}, {treatment}, {nameTreatment}, {quantity} ")

def form(request):
    form = citaPaciente()
    return render (request, "hospitalapp/form.html", {"form": form})
    