"""
URL configuration for book_tracking_app project.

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
from book_app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/',views.SignUpView.as_view(),name='register'),
    path('otp/verify/',views.OtpVerificationView.as_view(),name='verify-otp'),
    path('signin/',views.SignInView.as_view(),name='sign-in'),
    path('profile/add/',views.UserProfileView.as_view(),name='prof-create'),
    path('profile/details/',views.ProfileDetailView.as_view(),name='prof-detail'),
    path('index/',views.IndexView.as_view(),name='index-page'),
    path('books/add/',views.BookCreateView.as_view(),name='book-create'),
    path('books/shelf/',views.BookShelfView.as_view(),name='book-list'),
    path('books/<int:pk>/remove/',views.BookDeleteView.as_view(),name='book-remove'),
    path('books/<int:pk>/change/',views.BookUpdateView.as_view(),name='book-edit'),
    path('signout/',views.SignOutView.as_view(),name='sign-out'),
    path('pdf/<int:pk>/', views.PdfDisplayView.as_view(),name='display_pdf'),
    path('profile/<int:pk>/change/',views.ProfileUpdateView.as_view(),name='profile-edit'),
    path('profile/<int:pk>/remove/',views.ProfileDeleteView.as_view(),name='profile-remove'),
    path('',views.LandingView.as_view(),name='landing-page'),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
