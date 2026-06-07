from django.shortcuts import render, redirect
from .forms import PersonForm  
from  .models import Person
from django.http import HttpResponse


# from django.shortcuts import render, redirect
# from .forms import PersonForm
# from .models import Person


def home(request):
    return render(request, 'base.html') 

def create_person(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('person_list')
    else:
        form = PersonForm()
    return render(request, 'create_person.html', {'form': form})

def person_list(request):
    people = Person.objects.all()
    return render(request, 'person_list.html', {'people': people})
from django.shortcuts import render, redirect, get_object_or_404
from .forms import PersonForm
from .models import Person

def create_person(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('person_list')
    else:
        form = PersonForm()
    return render(request, 'create_person.html', {'form': form})


def person_list(request):
    people = Person.objects.all()
    return render(request, 'person_list.html', {'people': people})


def edit_person(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    if request.method == 'POST':
        form = PersonForm(request.POST, instance=person)
        if form.is_valid():
            form.save()
            return redirect('person_list')
    else:
        form = PersonForm(instance=person)
    return render(request, 'edit_person.html', {'form': form})


def delete_person(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    if request.method == 'POST':
        person.delete()
        return redirect('person_list')
    return render(request, 'delete_confirm.html', {'person': person})

def create_person_view(request):
    if request.method == 'POST':
        # Debugging: Print submitted data
        print("POST Data:", request.POST)

        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        address = request.POST.get('address')

        # Check if any field is missing or empty
        if not name or not email or not age or not address:
            return HttpResponse("All fields are required!", status=400)

        # Save to the database
        Person.objects.create(
            name=name,
            email=email,
            age=int(age),  # Ensure age is stored as integer
            address=address
        )

        return redirect('person_list')

    return render(request, 'create_person.html')

def delete_person(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    person.delete()
    return redirect('person_list')




