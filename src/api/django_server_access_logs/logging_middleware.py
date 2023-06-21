from .models import AccessLogsModel
from django.utils import timezone
import logging


class AccessLogsMiddleware(object):

    def __init__(self, get_response=None):
        self.get_response = get_response
        # One-time configuration and initialization.

    def __call__(self, request):
        # create session
        if not request.session.session_key:
            request.session.create()

        access_logs_data = dict()

        # get the request path
        access_logs_data["path"] = request.path

        # DO NOT get the client's IP address
        access_logs_data["method"] = request.method
        # get referring URL (where the user comes from)
        # truncate referrer string to 512 chars
        referrer = request.META.get('HTTP_REFERER', None)
        if (referrer is not None):
            referrer = referrer[:512]
        else:
            referrer = ""
        access_logs_data["referrer"] = referrer
        # users are identified by anonymous session id
        access_logs_data["session_key"] = request.session.session_key

        data = dict()
        data["get"] = dict(request.GET.copy())
        data['post'] = dict(request.POST.copy())

        # remove password form post data for security reasons
        keys_to_remove = ["password", "csrfmiddlewaretoken"]
        for key in keys_to_remove:
            data["post"].pop(key, None)

        access_logs_data["data"] = data
        access_logs_data["timestamp"] = timezone.now()

        try:
            AccessLogsModel(**access_logs_data).save(using='stats')
        except Exception as e:
            logging.error(e)

        response = self.get_response(request)
        return response
