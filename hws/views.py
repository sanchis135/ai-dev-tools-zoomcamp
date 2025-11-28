from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from .models import Hw
from .forms import HwForm


def hw_list(request):
    hws = Hw.objects.all().order_by("due_date")
    return render(request, "home.html", {"hws": hws})


def hw_create(request):
    if request.method == "POST":
        form = HwForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("hw_list")
    else:
        form = HwForm()
    return render(request, "hw_form.html", {"form": form})


def hw_update(request, pk):
    hw = get_object_or_404(Hw, pk=pk)
    if request.method == "POST":
        form = HwForm(request.POST, instance=hw)
        if form.is_valid():
            form.save()
            return redirect("hw_list")
    else:
        form = HwForm(instance=hw)
    return render(request, "hw_form.html", {"form": form})


def hw_delete(request, pk):
    hw = get_object_or_404(Hw, pk=pk)
    if request.method == "POST":
        hw.delete()
        return redirect("hw_list")
    return render(request, "hw_confirm_delete.html", {"hw": hw})


def hw_toggle_complete(request, pk):
    hw = get_object_or_404(Hw, pk=pk)
    hw.is_completed = not hw.is_completed
    hw.save()
    return redirect("hw_list")
