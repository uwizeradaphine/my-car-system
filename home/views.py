from django.shortcuts import render, redirect
from home.models import Car

# Create your views here.
def add_car(request):
    if request.method == "POST":
        body = request.POST
        name = body.get("name_owner")
        model= body.get("model")
        plate= body.get("plate_number" )
        email= body.get("email")

        new_car= Car() 
        new_car.name= name 
        new_car.car_model= model
        new_car.plate= plate
        new_car.email= email
        new_car.save() 
        return redirect("/")
    return render(request, "add.html")

def view_car(request):
    cars= Car.objects.all()
    return render (request, "car_list.html", {"cars":cars}) # "cars";cars is context for this case

def edit_car(request, id ): # id its to help us get particulars of the car we want to edit
    car_edit= Car.objects.get(id=id)
    if request.method =="POST":
        body= request.POST
        car_edit.name= body.get("name_owner") 
        car_edit.car_model= body.get("model")
        car_edit.plate= body.get("plate_number")
        car_edit.email=body.get("email")
        car_edit.save()
        return redirect("/")
    
    return render(request, "edit.html", {"car": car_edit})

def delete_car(request, id):
    car = Car.objects.get(id=id)

    if request.method == "POST":
        car.delete()
        return redirect("/")

    return render(request, "delete.html", {"car": car})








