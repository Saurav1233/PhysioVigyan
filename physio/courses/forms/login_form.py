from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

class LoginForm(AuthenticationForm):
    email = forms.EmailField(max_length=50, required=True)
    
    class Meta:
        model = User
        fields = ('email', 'password')
    
    def clean(self):
        email = self.cleaned_data.get('email')
        password = self.cleaned_data.get('password')
        
        if email and password:
            try:
                # First check if user exists
                user = User.objects.get(email=email)
                # If user exists, try to authenticate
                result = authenticate(email=user.email, password=password)
                
                if result is not None:
                    login(self.request, result)
                    return result
                else:
                    raise forms.ValidationError('Invalid password. Please try again.')
                    
            except User.DoesNotExist:
                # Specific message when user doesn't exist
                raise forms.ValidationError(
                    "This email is not registered. Please sign up first."
                )
            except Exception as e:
                # Handle any other exceptions
                raise forms.ValidationError('An error occurred during login. Please try again.')
        
        return self.cleaned_data