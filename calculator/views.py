from django.shortcuts import render
from rest_framework import viewsets
from .models import Calculation
from .serializer import CalculationSerializer
from .forms import CalculatorForm
from .services import calculate_expression

def calculator_view(request):
    form = CalculatorForm()
    result = None
    error = None
    history = Calculation.objects.all().order_by('-created_at')[:10]

    if request.method == "POST":
        form = CalculatorForm(request.POST)
        if form.is_valid():
            expr = form.cleaned_data['expression']
            try:
                calc_obj = Calculation(expression=expr)
                calc_obj.clean_expression() # Tekshirish
                result = calculate_expression(expr)
                calc_obj.result = result
                calc_obj.save()
            except Exception as e:
                error = str(e)

    return render(request, 'calculator.html', {
        'form': form, 'result': result, 'error': error, 'history': history
    })

class CalculationViewSet(viewsets.ModelViewSet):
    queryset = Calculation.objects.all()
    serializer_class = CalculationSerializer

    def perform_create(self, serializer):
        expr = serializer.validated_data['expression']
        result = calculate_expression(expr)
        serializer.save(result=result)


