from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from .forms import DiaryEntryForm
from .models import DiaryEntry


def home(request):
    return render(request, "diary/home.html")


@login_required
def dashboard(request):
    entries = DiaryEntry.objects.filter(user=request.user)
    return render(
        request,
        "diary/dashboard.html",
        {
            "today": timezone.localdate(),
            "entry_count": entries.count(),
            "recent_entries": entries.order_by("-created_at")[:4],
        },
    )


@login_required
def entry_list(request):
    entries = DiaryEntry.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "diary/entry_list.html", {"entries": entries})


@login_required
def entry_detail(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk, user=request.user)
    return render(request, "diary/entry_detail.html", {"entry": entry})


@login_required
@require_http_methods(["GET", "POST"])
def entry_create(request):
    form_data = request.POST if request.method == "POST" else None
    form = DiaryEntryForm(form_data)
    if request.method == "POST" and form.is_valid():
        entry = form.save(commit=False)
        entry.user = request.user
        entry.save()
        messages.success(request, "Your diary entry was saved.")
        return redirect("diary:entry_detail", pk=entry.pk)

    return render(
        request,
        "diary/entry_form.html",
        {"form": form, "today": timezone.localdate()},
    )


@login_required
@require_http_methods(["GET", "POST"])
def entry_update(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk, user=request.user)
    form_data = request.POST if request.method == "POST" else None
    form = DiaryEntryForm(form_data, instance=entry)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your diary entry was updated.")
        return redirect("diary:entry_detail", pk=entry.pk)

    return render(
        request,
        "diary/entry_form.html",
        {"form": form, "entry": entry},
    )


@login_required
@require_http_methods(["GET", "POST"])
def entry_delete(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk, user=request.user)
    if request.method == "POST":
        title = entry.title
        entry.delete()
        messages.success(request, f'"{title}" was deleted.')
        return redirect("diary:entry_list")

    return render(request, "diary/entry_confirm_delete.html", {"entry": entry})
