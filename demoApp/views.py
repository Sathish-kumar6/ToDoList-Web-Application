from django.shortcuts import render,redirect
from .models import TASK

# Create your views here.
def IndexPageResponse(request):
    AllTask = TASK.objects.all()

    Task = TASK.objects.all()
    TotalTask = Task.count()
    
    CompleteTask = TASK.objects.filter(IS_COMPLETED = True).count()
        
    PendingTask = TASK.objects.filter(IS_COMPLETED = False).count()
    
    return render(request,'./index.html',context={'totaltask':TotalTask,'completedtask':CompleteTask, 'pendingtask':PendingTask,'NewTask':AllTask,'NewTask':AllTask})

def AddTaskPageResponse(request):
    Task = request.POST.get('Enter task')
    if Task != " ":
        obj = TASK()
        obj.TASK_NAME = Task
        obj.save()
    return redirect('/displayalltask')

def DisplayAllTask(request):
    AllTask = TASK.objects.all()
    return render(request,'./index.html')

#DELETE TASK
def DeleteTask(request, id):
    DeleteTask = TASK.objects.get(id = id)
    DeleteTask.delete()

    return redirect('/homepage')

#COMPLETED TASK
def CompletedTask(request,id):
    TaskCompleted = TASK.objects.get(id = id)
    TaskCompleted.IS_COMPLETED = not TaskCompleted.IS_COMPLETED
    TaskCompleted.save()

    return redirect('/homepage')
