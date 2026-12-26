from django import forms
from .models import Account

class RegistrationForm(forms.ModelForm):
    password= forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": "Enter Password",
        "class":"form-control"
    }))
  
    confirm_password= forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": "Confirm Password"
    }))

    class Meta:
        model = Account
        fields = ['first_name','last_name','phone','email','password']
        
    def __init__(self, *args, **kwargs):
        super(RegistrationForm,self).__init__(*args, **kwargs)
        self.fields['first_name'].widget.attrs['placeholder']='Enter First Name'
        self.fields['last_name'].widget.attrs['placeholder']='Enter last Name'
        self.fields['phone'].widget.attrs['placeholder']='Enter Phone no.'
        self.fields['email'].widget.attrs['placeholder']='Enter Email'
        for field in self.fields:
            self.fields[field].widget.attrs['class']='form-control' #it'll loop through all the field we've and assign all the widget attribute class to all the fields
    
    def clean(self):
        cleaned_data=super(RegistrationForm,self).clean()
        password=cleaned_data.get('password')
        confirm_password=cleaned_data.get('confirm_password')
        
        if password !=confirm_password:
            raise forms.ValidationError(
                "password didn't matched"
            )
