from django.urls import path
from django.contrib import admin
from django.urls import path,include
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth.decorators import login_required
urlpatterns = [
    path('',views.predict_view,name='predict'),
  

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
