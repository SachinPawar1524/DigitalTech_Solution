from django import forms
from .models import AdmissionInquiry
class AdmissionInquiryForm(forms.ModelForm):
    class Meta:
        model=AdmissionInquiry
        fields=['name','phone','email','course','message']
        widgets={'name':forms.TextInput(attrs={'placeholder':'Your full name'}),'phone':forms.TextInput(attrs={'placeholder':'Mobile number'}),'email':forms.EmailInput(attrs={'placeholder':'Email (optional)'}),'message':forms.Textarea(attrs={'placeholder':'What course are you interested in?','rows':3})}
