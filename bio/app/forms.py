from django import forms
from .models import Ecosystem, GovernanceProposal, CustomUser
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('email', 'username', 'role', 'password1', 'password2')

class EcosystemForm(forms.ModelForm):
    class Meta:
        model = Ecosystem
        fields = ['name', 'dna_sequence', 'complexity']
        widgets = {
            'dna_sequence': forms.Textarea(attrs={'rows': 4, 'class': 'dna-input'}),
        }

class ProposalForm(forms.ModelForm):
    class Meta:
        model = GovernanceProposal
        fields = ['title', 'description']

