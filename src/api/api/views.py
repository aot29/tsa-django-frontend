# -*- coding: utf-8 -*-
import logging
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_protect
from django.core.exceptions import ValidationError
from api.TSAAuthBackend import TSAGuestBackend

logging.basicConfig(level='INFO')

@csrf_protect
def login_html(request):
    """
    Render the login form
    """
    # put POST parameters in a dict
    params = dict(request.POST.items())
    context = {}

    try:
        if 'login' in params:
            # validation
            validation_errors = []
            if 'login_name' not in params or not params['login_name']:
                validation_errors.append(ValidationError('no_login_name'))
            if 'password' not in params or not params['password']:
                validation_errors.append(ValidationError('no_password'))            
            if len(validation_errors) > 1:
                raise ValidationError(validation_errors)
            else:
                # attempt to login as anonymous user guest
                backend = TSAGuestBackend()
                user = backend.authenticate(request, params['login_name'], params['password'])

                # authentication failed
                if (not user) or (user.is_authenticated==False and user.is_anonymous==False):
                    raise Exception('user_authentication_failed')
                
                # authenticated user, redirect to search page
                request.session['user_id'] = user.id
                return redirect('/search/query.html')

        else:
            # no login credentials submitted, show login form
            return render(request, 'login.html', context)

    except ValidationError as error:
        # validation errors are handled client-side
        logging.exception(error)
        context['validation_error'] = error
        return render(request, 'login.html', context)
    except Exception as error:
        logging.exception(error)
        context['error'] = error
        return render(request, 'login.html', context)

def logout_html(request):
    """Force user logout by deleting the user from the session"""
    if 'user' in request.session:
        del request.session['user']
    return redirect('/login')
    
    