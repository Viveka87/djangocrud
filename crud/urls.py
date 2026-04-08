from . import views
from django.urls import path

urlpatterns = [
    path('',views.index,name='index'),
    path('add/',views.add_stud,name='add_student'),
    path('edit/<int:id>/',views.edit,name='edit_student'),
    path('delete/<int:id>',views.delete,name='delete_student')
    
]
