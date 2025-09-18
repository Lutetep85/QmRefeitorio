"""
URL configuration for refeitorio project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from refeitorioapp.views import home, menu, horarios, contato, cardapio_atual, administracao, sugerir_prato
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    #path('', include('refeitorio.urls')),
    path('', home, name='index'),
    path('menu/', menu, name='menu'),
    path('horarios/', horarios, name='horarios'),
    path('contato/', contato, name='contato'),
    path('administracao/', administracao, name='Administração'),
    path('cardapio/', cardapio_atual, name='cardapio_atual'),
    path('sugerir-prato/', sugerir_prato, name='sugerir_prato'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)