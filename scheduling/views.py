from django.shortcuts import render, redirect
from django.views import View
from .forms import AssignedCourseForm

class pageView(View):
    template_name = 'index.html'

    def get(self, request):
        return render(request, self.template_name)


class AddSchedView(View):
    template_name = 'addSched.html'

    def get(self, request):
        form = AssignedCourseForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = AssignedCourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
        return render(request, self.template_name, {'form': form})