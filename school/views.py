from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

# 📋 Liste
def student_list(request):
    query = request.GET.get('q')
    students = Student.objects.all()

    if query:
        students = students.filter(nom__icontains=query)

    return render(request, 'school/student_list.html', {'students': students})

# ➕ Ajouter
def add_student(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('list')
    return render(request, 'school/student_form.html', {'form': form})

# ✏️ Modifier
def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('list')
    return render(request, 'school/student_form.html', {'form': form})

# ❌ Supprimer
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect('list')

    return render(request, 'school/confirm_delete.html', {'student': student})