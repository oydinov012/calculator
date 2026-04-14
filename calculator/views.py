from django.shortcuts import render
from rest_framework import viewsets, permissions

from .models import Calculation
from .serializer import CalculationSerializer
from .forms import CalculatorForm
from .services import calculate_expression


def calculator_view(request):
    if not request.session.session_key:
        request.session.create()
    
    s_key = request.session.session_key
    form = CalculatorForm()
    result = None
    error = None

    if request.method == "POST":
        form = CalculatorForm(request.POST)
        if form.is_valid():
            expr = form.cleaned_data['expression']
            try:
                calc_obj = Calculation(expression=expr, session_key=s_key)
                
                calc_obj.clean_expression() 
                
                result = calculate_expression(expr)
                
                calc_obj.result = result
                calc_obj.save()
                
            except Exception as e:
                error = str(e)

    history = Calculation.objects.filter(session_key=s_key).order_by('-created_at')[:10]

    return render(request, 'calculator.html', {
        'form': form, 
        'result': result, 
        'error': error, 
        'history': history
    })


# --- 2. API VIEWSET (REST API uchun) ---

class CalculationViewSet(viewsets.ModelViewSet):
  
    serializer_class = CalculationSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        s_key = self.request.session.session_key
        if not s_key:
            return Calculation.objects.none()
        return Calculation.objects.filter(session_key=s_key).order_by('-created_at')

    def perform_create(self, serializer):
        if not self.request.session.session_key:
            self.request.session.create()
            
        s_key = self.request.session.session_key
        expr = serializer.validated_data['expression']
        
        result = calculate_expression(expr)
        serializer.save(session_key=s_key, result=result)