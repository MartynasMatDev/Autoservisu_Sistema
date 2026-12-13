from django import forms

from apps.main.forms import CarbonFormMixin, DateInput
from apps.orders.models import Uzsakymas
from apps.inventory.models import Dalis

class UzsakymoDalisForm(forms.Form):
    dalis = forms.ModelChoiceField(queryset=Dalis.objects.all(), widget=forms.HiddenInput)
    kiekis = forms.IntegerField(min_value=1, initial=1, label="Kiekis")

class UzsakymasForm(CarbonFormMixin, forms.ModelForm):
    class Meta:
        model = Uzsakymas
        fields = (
            "vizitas",
            "paslaugos",
            "planuojama_pabaigos_data",
            "busena",
            "pastaba",
        )
        widgets = {
            "paslaugos": forms.CheckboxSelectMultiple(),
            "planuojama_pabaigos_data": DateInput(),
            "pastaba": forms.Textarea(attrs={"rows": 3}),
        }


class MeistroUzsakymasForm(CarbonFormMixin, forms.ModelForm):
    """What a mechanic may change on an assigned order."""

    class Meta:
        model = Uzsakymas
        fields = ("busena", "pastaba")
        widgets = {"pastaba": forms.Textarea(attrs={"rows": 3})}
