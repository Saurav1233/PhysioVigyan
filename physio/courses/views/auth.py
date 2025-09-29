from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django import forms
from django.contrib import messages
from django.views import View
from django.urls import reverse
from courses.forms import RegistrationForm

class SignupView(View):
    template_name = "courses/signup.html"

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        form = RegistrationForm()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('login')
        
        messages.error(request, "Invalid credentials")
        return render(request, self.template_name, {'form': form})


class LoginForm(AuthenticationForm):
    email = forms.EmailField(
        max_length=50, 
        required=True,
        widget=forms.EmailInput(attrs={'autocomplete': 'off'})
    )
    remember_me = forms.BooleanField(required=False, widget=forms.CheckboxInput())

    class Meta:
        model = User
        fields = ('email', 'password')

    def clean(self):
        email = self.cleaned_data.get('email')
        password = self.cleaned_data.get('password')
        
        if email and password:
            try:
                user = User.objects.get(email=email)
                result = authenticate(username=user.username, password=password)
                
                if result is not None:
                    return self.cleaned_data
                else:
                    raise forms.ValidationError('Invalid credentials')

            except User.DoesNotExist:
                raise forms.ValidationError('User does not exist')
            except Exception:
                raise forms.ValidationError('Something went wrong, try again later')
        
        return self.cleaned_data


class LoginView(View):
    template_name = 'courses/login.html'
    
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        form = LoginForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = LoginForm(data=request.POST)

        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            remember_me = form.cleaned_data.get('remember_me', False)

            try:
                user = User.objects.get(email=email)
                user = authenticate(username=user.username, password=password)

                if user is not None:
                    login(request, user)

                    if not remember_me:
                        request.session.set_expiry(0)

                    # Check if the user is an admin
                    if user.is_superuser:
                        return redirect(reverse('admin:index'))  # Redirect to Django admin panel
                    
                    next_url = request.GET.get('next', 'home')
                    return redirect(next_url)
                else:
                    messages.error(request, 'Invalid credentials')

            except User.DoesNotExist:
                messages.error(request, 'User does not exist')
            except Exception:
                messages.error(request, 'Something went wrong, try again later')

        return render(request, self.template_name, {'form': form})

    
def signout(request):
    logout(request)
    return redirect('home')
