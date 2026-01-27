from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('manager/', views.manager, name='manager'),
    path('signup/',views.signup, name='signup'),
    path('signin/',views.signin,name='signin'),
    path('logout/', views.logout_view, name='logout'),   

]
