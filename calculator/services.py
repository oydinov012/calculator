def calculate_expression(expression):
    """
    Matematik ifodani hisoblovchi biznes logika.
    """
    try:
        # eval() xavfli bo'lishi mumkin, shuning uchun modeldagi 
        # regex tekshiruvi bu yerda juda muhim.
        result = eval(expression, {"__builtins__": None}, {})
        return float(result)
    except Exception as e:
        raise ValueError(f"Hisoblashda xatolik: {e}")