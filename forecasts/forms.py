from django import forms

class AddCityForm(forms.Form):
    name = forms.CharField(
        label="City name",
        help_text="e.g., Chennai, London, San Francisco"
    )
