from django import forms


class DisplayPreferencesForm(forms.Form):
    large_text = forms.BooleanField(required=False)
    high_contrast = forms.BooleanField(required=False)


class SampleForm(forms.Form):
    """SAMPLE form for the component gallery only. It is never submitted or stored."""

    first_name = forms.CharField(
        label="First name",
        max_length=50,
        help_text="SAMPLE field. Use the name you want mentors to see.",
        widget=forms.TextInput(attrs={"autocomplete": "given-name"}),
    )
    language = forms.ChoiceField(
        label="Language for lessons",
        choices=[("en", "English"), ("tw", "Asante Twi"), ("dag", "Dagbani")],
        widget=forms.RadioSelect,
        help_text="You can change this later.",
    )
    sms_reminders = forms.BooleanField(
        label="Send me lesson reminders by SMS",
        required=False,
        help_text="Reminders never include course details or your name.",
    )
