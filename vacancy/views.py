from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Vacancy, Application


@login_required(login_url='login')
def home(request):
    vacancies = Vacancy.objects.all()
    search = request.GET.get('search')
    if search:
        vacancies = vacancies.filter(title__icontains=search)
    bolo = request.GET.get('bolo')
    poyon = request.GET.get('poyon')
    if bolo:
        vacancies = vacancies.filter(salary__gte=bolo)
    if poyon:
        vacancies = vacancies.filter(salary__lte=poyon)
    poyon = request.GET.get('poyon')
    return render(request, "home.html", {"vacancies": vacancies})



@login_required(login_url='login')
def vacancy_detail(request, vacancy_id):
    vacancy = get_object_or_404(Vacancy, id=vacancy_id)

    applied = Application.objects.filter(
        vacancy=vacancy, user=request.user
    ).exists()

    return render(request, "vacancy_detail.html", {
        "vacancy": vacancy,
        "applied": applied
    })



@login_required(login_url='login')
def apply_vacancy(request, vacancy_id):
    vacancy = get_object_or_404(Vacancy, id=vacancy_id)

    if Application.objects.filter(vacancy=vacancy, user=request.user).exists():
        return redirect("vacancy_detail", vacancy_id=vacancy_id)

    Application.objects.create(
        vacancy=vacancy,
        user=request.user
    )

    return redirect("my_vacancies")

@login_required(login_url='login')
def my_vacancies(request):
    apps = Application.objects.filter(user=request.user)
    return render(request, "my_vacancies.html", {"apps": apps})

@login_required(login_url='login')
def add_vacancy(request):
    if not request.user.is_staff:
        return HttpResponseForbidden()

    if request.method == "POST":
        Vacancy.objects.create(
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            salary=request.POST.get("salary"),
            image=request.FILES.get("image")
        )
        return redirect("home")

    return render(request, "add_vacancy.html")


@login_required
def edit_vacancy(request, pk):
    if not request.user.is_staff:
        return HttpResponseForbidden()

    vacancy = get_object_or_404(Vacancy, id=pk)

    if request.method == "POST":
        vacancy.title = request.POST.get("title")
        vacancy.description = request.POST.get("description")
        vacancy.salary = request.POST.get("salary")

        if request.FILES.get("image"):
            vacancy.image = request.FILES.get("image")

        vacancy.save()
        return redirect("vacancy_detail", vacancy_id=vacancy.id)

    return render(request, "edit_vacancy.html", {"vacancy": vacancy})


@login_required(login_url='login')
def delete_vacancy(request, vacancy_id):
    if not request.user.is_staff:
        return HttpResponseForbidden()

    vacancy = get_object_or_404(Vacancy, id=vacancy_id)
    vacancy.delete()
    return redirect("home")
