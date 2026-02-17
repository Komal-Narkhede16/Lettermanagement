"""
URL configuration for data project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from  letter import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('incoming/',views.incomingletters,name="incomingletter"),
    
    path('outgoining/', views.outgoing_view, name='outgoiningletter'),
     
     path('search/', views.incoming_letters, name='search'),
     path('searchO/', views.outgoining_letters, name='searchO'),

     


    path('add_student_course/', views.add_student_course, name='add_student_course'),
    

    path('login/', views.login_view, name='login'),
    path('home/',views.home, name = 'home' ),
     path('HomeAdmin/',views.HomeAdmin, name = 'HomeAdmin' ),


    path('signup/', views.register_user, name='register'),


    path('edit/<int:id>/', views.edit_letter, name='edit_letter'),
    path('delete/<int:id>/', views.delete_letter, name='delete_letter'),
    path('delete_all/', views.delete_all_letters, name='delete_all_letters'),


    path('outgoing/edit/<int:pk>/', views.edit_letterO, name='edit_letterO'),
    path('outgoing/delete/<int:pk>/', views.delete_letterO, name='delete_letterO'),

    path('outgoing/delete-all/', views.delete_all_outgoing, name='delete_all_outgoing'),


    path('deactivate/', views.delete_user, name='delete_user'),

     path('reactivate/', views.reactivate_user, name='reactivate_user'),

      path('delete-account/', views.permanently_delete_user, name='permanent_delete'),

       path('export-history/', views.export_history_to_excel, name='export_history'),
       path('export-outgoing-history/', views.export_outgoing_history_to_excel, name='export_outgoing_history'),


        path('check_username/', views.check_username, name='check_username'),
    path('reset_password/', views.reset_password, name='reset_password'),

    



    

     path('aadmin/', views.admin_view, name='admin'),

     path('logout', views.logout_view, name='logout'), 
     path('logouts', views.logout_views, name='logouts'),
       
     


    
]


       








  
    
      



   
    



