from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_http_methods, require_POST

from .components import COMPONENTS
from .forms import DisplayPreferencesForm, SampleForm
from .preferences import save_preferences


def gallery(request):
    context = {
        "components": COMPONENTS,
        "sample_form": SampleForm(auto_id="sample-%s"),
        # Bound with empty data so the gallery shows the error state.
        "sample_form_errors": SampleForm(data={}, auto_id="sample-err-%s"),
    }
    return render(request, "talk_ui/gallery.html", context)


@require_http_methods(["GET"])
def display_settings(request):
    return render(request, "talk_ui/display_settings.html")


@require_POST
def set_preferences(request):
    form = DisplayPreferencesForm(request.POST)
    form.is_valid()  # two optional booleans: always valid
    save_preferences(request, form.cleaned_data)
    messages.success(request, "Display settings saved.")
    next_url = request.POST.get("next", "")
    if not url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()},
                                           require_https=request.is_secure()):
        next_url = reverse("talk_ui:display_settings")
    return redirect(next_url)
