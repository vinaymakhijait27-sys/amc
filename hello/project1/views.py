from django.shortcuts import render
from django.http import HttpResponse

def project1(request):
    peoples = [
        {'name': 'Vinay', 'age': 20},
        {'name': 'Amit', 'age': 23},
        {'name': 'Akshat', 'age': 53},
        {'name': 'Bhavya', 'age': 33},
        {'name': 'Somya','age': 35}
    ] 

    # This is okay for debugging
    for person in peoples:
        print(person)

    return render(request, "index.html", context={'peoples': peoples})
