from django.shortcuts import redirect

def signin_req(func):

    def wrapper(request,*args,**kwargs):

        if not request.user.is_authenticated:

            return redirect('landing-page')
        
        else:

            return func(request,*args,**kwargs)

    return wrapper