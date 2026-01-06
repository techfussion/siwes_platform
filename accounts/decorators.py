from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import redirect

def student_required(function=None, redirect_url='/'):
    actual_decorator = user_passes_test(
        lambda u: u.is_authenticated and u.is_student(),
        login_url=redirect_url
    )
    if function:
        return actual_decorator(function)
    return actual_decorator

def company_required(function=None, redirect_url='/'):
    actual_decorator = user_passes_test(
        lambda u: u.is_authenticated and u.is_company(),
        login_url=redirect_url
    )
    if function:
        return actual_decorator(function)
    return actual_decorator