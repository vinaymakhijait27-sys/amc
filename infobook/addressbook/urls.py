from django.urls import path
from . import views

urlpatterns = [
    

    path('', views.home, name='home'),  # Homepage with buttons like "+ Add New Person"
    path('create/', views.create_person_view, name='create_person'),  # Form page
    path('list/', views.person_list, name='person_list'),  # Shows all entries
    path('edit/<int:person_id>/', views.edit_person, name='edit_person'),
    path('delete/<int:person_id>/', views.delete_person, name='delete_person'),
    
]
