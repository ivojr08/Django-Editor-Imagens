from django import forms

class ImageEditForm(forms.Form):
    image    = forms.ImageField(required=False, label="Upload")
    snapshot = forms.CharField(widget=forms.HiddenInput, required=False)

    rotation   = forms.FloatField(min_value=-180, max_value=180, initial=0,  label="Rotação (°)")
    scale      = forms.FloatField(min_value=0.1, max_value=3,   initial=1,  label="Escala")
    shear      = forms.FloatField(min_value=-45,  max_value=45,  initial=0,  label="Shear (°)")
    brightness = forms.FloatField(min_value=0.1, max_value=3,   initial=1,  label="Brilho")
    contrast   = forms.FloatField(min_value=0.1, max_value=3,   initial=1,  label="Contraste")

    intensity  = forms.ChoiceField(
        choices=[('gamma', 'Gama'), ('log', 'Logarítmica')],
        required=False, label="Transformação"
    )
    negative   = forms.BooleanField(required=False, label="Negativo")