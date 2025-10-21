from django.shortcuts import render

def colour(request):
    if request.method == 'POST':
        select_name = request.POST.get('name')
        select_color = request.POST.get('color')
        data = request.POST
        return render(request, 'out.html', {
            'name': select_name,
            'color': select_color,
            'data': data
        })
    else:
        return render(request, 'color.html')