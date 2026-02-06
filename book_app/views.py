from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import View
from book_app.models import User,UserOtp,Book,UserProfile
from random import randint
from book_app.forms import SignUpForm,OtpVerificationForm,LoginForm,BookForm,ProfileCreateForm
from django.contrib import messages
from django.core.mail import send_mail
from django.contrib.auth import authenticate,login,logout
from django.http import FileResponse 
from book_app.decorators import signin_req
from django.utils.decorators import method_decorator

def generate_otp(user_id):

    otp = randint(10000,100000)

    otp += user_id

    return str(otp)

class SignUpView(View):

    template_name = 'user_register.html'

    form_class = SignUpForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class()

        return render(request,self.template_name,{'form':form_instance})
    
    def post(self,request,*args,**keargs):

        form_data = request.POST

        form_instance = self.form_class(form_data)

        if form_instance.is_valid():

            user_instance = form_instance.save(commit=False)

            user_instance.is_active = False

            user_instance.save()

            otp = generate_otp(user_instance.id)

            UserOtp.objects.create(owner = user_instance,otp = otp)

            send_mail(
                'Book Tracker App Email Verification',
                f'Your OTP is {otp}',
                'ashwinchandran110@gmail.com',
                ['ashwinchandran001@gmail.com'],
                fail_silently= True
            )

            messages.success(request,'OTP has been sent to your email')

            return redirect('verify-otp')
        
        messages.error(request,'Failed to create account')

        return render(request,self.template_name,{'form':form_instance})
    
class OtpVerificationView(View):

    template_name = 'otp_verify.html'

    form_class = OtpVerificationForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class() 

        return render(request,self.template_name,{'form':form_instance})

    def post(self,request,*args,**kwargs):

        form_data = request.POST

        form_instance = self.form_class(form_data)

        if form_instance.is_valid():

            validated_data = form_instance.cleaned_data

            otp = validated_data.get('otp')

            otp_obj = get_object_or_404(UserOtp,otp = otp)

            user_obj = get_object_or_404(User,username = otp_obj.owner)

            user_obj.is_active = True

            user_obj.is_verified = True

            user_obj.save()

            otp_obj.delete()

            messages.success(request,'OTP Verified')

            return redirect('sign-in')

        messages.error(request,'OTP Verification Failed!')

        return render(request,self.template_name,{'form':form_instance})    

class SignInView(View):

    template_name = 'user_signin.html'

    form_class = LoginForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class()

        return render(request,self.template_name,{'form':form_instance})
    
    def post(self,request,*args,**kwargs):

        form_data = request.POST

        form_instance = self.form_class(form_data)

        if form_instance.is_valid():

            validated_data = form_instance.cleaned_data

            u_name = validated_data.get('username')

            passw = validated_data.get('password')

            user_obj = authenticate(request,username = u_name,password = passw)

            if user_obj:

                login(request,user_obj)

                messages.success(request,'Authentication Completed')

                return redirect('index-page' if UserProfile.objects.filter(owner=request.user).exists() else 'prof-create')
            
        messages.error(request,'Invalid Credentials')

        return render(request,self.template_name,{'form':form_instance})

@method_decorator(signin_req,name='dispatch')  
class UserProfileView(View):

    template_name = 'user-profile.html'

    form_class = ProfileCreateForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class()

        return render(request,self.template_name,{'form':form_instance})
    
    def post(self,request,*args,**kwargs):

        form_data = request.POST

        form_instance = self.form_class(form_data,files=request.FILES)

        if form_instance.is_valid():

            form_instance.instance.owner = request.user

            form_instance.save()

            messages.success(request,'Profile created successfully')

            return redirect('index-page')
        
        else:

            messages.error(request,'Failed to create profile!')

            return render(request,self.template_name,{'form':form_instance})

@method_decorator(signin_req,name='dispatch') 
class ProfileDetailView(View):

    template_name = 'profile-detail.html'

    def get(self,request,*args,**kwargs):

        if UserProfile.objects.filter(owner = request.user).exists():

            qs = UserProfile.objects.get(owner = request.user)

            return render(request,self.template_name,{'profile':qs})
        
        else:

            messages.error(request,'Profile not added yet!')

            return redirect('sign-in')

@method_decorator(signin_req,name='dispatch')         
class IndexView(View):

    template_name = 'index.html'

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)

@method_decorator(signin_req,name='dispatch')     
class BookCreateView(View):

    template_name = 'book-create.html'

    form_class = BookForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class()

        return render(request,self.template_name,{'form':form_instance})
    
    def post(self,request,*args,**kwargs):

        form_data = request.POST

        form_instance = self.form_class(form_data,files=request.FILES)

        if form_instance.is_valid():

            form_instance.instance.owner = request.user

            form_instance.save()

            messages.success(request,'Book has been added')

            return redirect('index-page')
        
        else:

            messages.error(request,'Failed to add book')

            return render(request,self.template_name,{'form':form_instance})

@method_decorator(signin_req,name='dispatch') 
class BookShelfView(View):

    template_name = 'book-list.html'

    def get(self,request,*args,**kwargs):

        qs = Book.objects.filter(owner = request.user)

        return render(request,self.template_name,{'books':qs})

@method_decorator(signin_req,name='dispatch')     
class BookDeleteView(View):

    def get(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        book_object = get_object_or_404(Book,id = id)

        book_object.delete()

        messages.success(request,'Book has been removed')

        return redirect('book-list')

@method_decorator(signin_req,name='dispatch') 
class BookUpdateView(View):

    template_name = 'book-edit.html'

    form_class = BookForm

    def get(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        book_object = get_object_or_404(Book,id = id)

        form_instance = self.form_class(instance=book_object)

        return render(request,self.template_name,{'form':form_instance})
    
    def post(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        form_data = request.POST

        book_object = get_object_or_404(Book,id = id)

        form_instance = self.form_class(form_data,files=request.FILES,instance=book_object)

        if form_instance.is_valid():

            form_instance.save()

            messages.success(request,'Book has been updated')

            return redirect('book-list')
        
        else:

            messages.error(request,'Failed to update book')

            return render(request,self.template_name,{'form':form_instance})

@method_decorator(signin_req,name='dispatch') 
class SignOutView(View):

    def get(self,request,*args,**kwargs):

        logout(request)

        return redirect('landing-page')

@method_decorator(signin_req,name='dispatch') 
class PdfDisplayView(View):

    template_name = 'display-pdf.html'

    def get(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        doc = get_object_or_404(Book,id = id)

        return FileResponse(doc.pdf_file.open('rb'), content_type='application/pdf')

@method_decorator(signin_req,name='dispatch') 
class ProfileUpdateView(View):

    template_name = 'profile-edit.html'

    form_class = ProfileCreateForm

    def get(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        profile_obj = get_object_or_404(UserProfile,id=id)

        form_instance = self.form_class(instance=profile_obj)

        return render(request,self.template_name,{'form':form_instance})
    
    def post(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        form_data = request.POST

        profile_object = get_object_or_404(UserProfile,id=id)

        form_instance = self.form_class(form_data,files=request.FILES,instance=profile_object)

        if form_instance.is_valid():

            form_instance.save()

            messages.success(request,'Profile updated successfully')

            return redirect('prof-detail')

        else:

            messages.error(request,'Failed to update profile')

            return render(request,self.template_name,{'form':form_instance}) 

@method_decorator(signin_req,name='dispatch') 
class ProfileDeleteView(View):

    def get(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        profile_obj = get_object_or_404(UserProfile,id=id)

        profile_obj.delete()

        messages.success(request,'Profile hase been removed')

        return redirect('index-page')
    
class LandingView(View):

    template_name = 'landing-page.html'

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)