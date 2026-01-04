import jinja2

template_string = """
{% macro multiply(x,y,precision)%}
    round({{x}} * {{y}},{{precision}})
{% endmacro %}

SELECT 
    {{ multiply('NIGHTS_BOOKED', 'BOOKING_AMOUNT',2) }} AS TOTAL_AMOUNT
"""

env = jinja2.Environment()
t = env.from_string(template_string)
print(t.render())
