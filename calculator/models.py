
from django.db import models
from django.core.exceptions import ValidationError
import re

class Calculation(models.Model):
    session_key = models.CharField(max_length=40, db_index=True, null=True, blank=True)
    expression = models.CharField(max_length=255, verbose_name="Kiruvchi ifoda")
    result = models.FloatField(null=True, blank=True, verbose_name="Natija")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Vaqti")

    def clean_expression(self):
        """
        Faqat raqamlar va matematik amallarni (+, -, *, /, ., (, )) qabul qiladi.
        Xavfsizlik uchun harflar va boshqa belgilarni taqiqlaydi.
        """
        allowed_pattern = r'^[0-9+\-*/().\s]+$'
        if not re.match(allowed_pattern, self.expression):
            raise ValidationError("Xato: Faqat sonlar va matematik amallar kiritilishi shart!")
        
    def save(self, *args, **kwargs):
        self.clean_expression()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.expression} = {self.result}"